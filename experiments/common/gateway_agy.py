"""HexaShell's model client, answered by an ``agy`` session that acts through its bash tool.

HexaShell stays unmodified: :class:`AgyGateway` takes the place of its API client. It starts one ``agy -p`` session
and exchanges cells with it through files. In the session's workspace, ``./robot`` sends a Python cell to HexaShell
and prints what the cell returned; pictures arrive as files that the model opens with its viewing tool. HexaShell still
runs the cells in its own sandbox, enforces the limits, checks success and writes the record.

Every reply is handed over as the API clients do it: text, thinking (the provider's summary) and token counts. agy
prints neither text nor thinking per step, so they are read from the transcript it keeps.

``agy`` runs inside bubblewrap. The home folder (HexaShell, the benchmark's code, earlier runs) and /tmp are hidden,
except for agy's own state and the workspace; agy's stored conversations are this run's only (``agy_state/``), so no
earlier episode can be read. Its only allowed shell command is ``./robot``; the rule holds for this session and is not
saved.
"""

from __future__ import annotations

import base64
import json
from pathlib import Path
import subprocess
import time

from hexashell.runtime.llm import GatewayError, Reply

HOME = Path.home()
STATE = HOME / ".gemini"
# what agy keeps of conversations, under antigravity-cli/: every run gets its own, empty at first
STORED = ("brain", "conversations", "implicit", "annotations", "media_cas", "knowledge")
STORED_FILES = ("conversation_summaries.db", "history.jsonl", "jetbox_summaries_proto.pb")

CLIENT = '''#!/usr/bin/python3
"""./robot < cell: run a Python cell. ./robot --finish STATUS "SUMMARY": end the episode."""
import json, os, sys, time
here = os.path.dirname(os.path.abspath(__file__))
box = os.path.join(here, ".box")
if len(sys.argv) > 1 and sys.argv[1] == "--finish":
    call = {"name": "finish", "arguments": {"status": (sys.argv[2:3] or ["stuck"])[0],
                                            "summary": " ".join(sys.argv[3:])}}
else:
    call = {"name": "python", "arguments": {"code": sys.stdin.read()}}
name = "%d-%d" % (time.time_ns(), os.getpid())
tmp = os.path.join(box, name + ".tmp")
with open(tmp, "w") as f:
    json.dump(call, f)
os.rename(tmp, os.path.join(box, name + ".request"))
answer = os.path.join(box, name + ".answer")
while not os.path.exists(answer):
    if os.path.exists(os.path.join(box, "closed")):
        sys.exit("The episode is over. Stop here.")
    time.sleep(0.1)
with open(answer) as f:
    print(f.read())
'''

HOW_TO = """You are controlling a simulated robot. The manual below was written for a tool `python(code)` and a
tool `finish(status, summary)`. Here you reach both through your shell, with the program `./robot` in the
current folder:

- `python(code)`: run this shell command, with your code between the two EOF lines:
./robot <<'EOF'
print(robot.state())
EOF
- `finish(status, summary)`: `./robot --finish stuck "what was achieved and what is missing"`

Rules of this setup:
- One `./robot` command at a time, and wait until it returns (a cell can take a minute or more). `./robot` is the
  only shell command that is allowed.
- Pictures are saved as files in this folder. The output names them; open every new one with your file viewing tool
  before your next command.
- Work only from the manual, the pictures and what `./robot` prints. Do not search the web or look for other files.
- Keep going, one cell after another, until `./robot` says that the episode is over. Do not stop to report or ask.
"""

NO_SAM3 = """
IMPORTANT for this run: the outlining service is not installed. `robot.find`, `robot.measure`, `robot.rim_pick` and
everything else that needs an outline fail. Locate things yourself instead: read pixels off the pictures
(`robot.look(cam, grid=True)` and `crop=`/`zoom=`) and turn them into 3-D points with
`robot.to_world(cam, (x, y))` or, more reliably, `robot.to_world('left', (x, y), pair=('right', (x2, y2)))`.
"""


def steps_after(run_dir: Path, conversation: str | None, last: int) -> list[dict]:
    """The model's steps in agy's transcript after step ``last``."""
    path = (run_dir / "agy_state" / "brain" / str(conversation) / ".system_generated" / "logs" / "transcript_full.jsonl")
    steps = []
    for line in path.read_text().splitlines() if path.exists() else []:
        try:
            step = json.loads(line)
        except ValueError:  # the line being written
            continue
        if step.get("type") == "PLANNER_RESPONSE" and step["step_index"] > last:
            steps.append(step)
    return steps


def sends(step: dict, code: str) -> bool:
    """Whether this step's shell command carried the cell ``code``."""
    text = "\n".join(line.rstrip() for line in code.strip().splitlines())
    for call in step.get("tool_calls") or []:
        command = str((call.get("args") or {}).get("CommandLine") or "")
        if "./robot" in command and text in "\n".join(line.rstrip() for line in command.splitlines()):
            return True
    return False


def joined(steps: list[dict]) -> dict:
    parts = {"text": [s["content"].strip() for s in steps if (s.get("content") or "").strip()],
             "reasoning": [s["thinking"].strip() for s in steps if (s.get("thinking") or "").strip()]}
    return {"text": "\n\n".join(parts["text"]), "reasoning": "\n\n".join(parts["reasoning"]) or None}


class AgyGateway:
    """HexaShell's model client, answered by the cells an agy session sends."""

    model = "gemini-4-neon-low"
    run_dir: Path
    extra = ""
    last: "AgyGateway | None" = None

    def __init__(self, *args, log=None, **kwargs):
        self.log = log or (lambda event: None)
        self.lost_s = 0.0
        self.ws = self.run_dir / "ws"
        self.box = self.ws / ".box"
        self.box.mkdir(parents=True)
        client = self.ws / "robot"
        client.write_text(CLIENT)
        client.chmod(0o755)
        self.proc: subprocess.Popen | None = None
        self.conversation: str | None = None
        self.pending: Path | None = None
        self.sessions = 0
        self.pictures = 0
        self.replies = 0
        self.read: dict[str, int] = {}  # per conversation: the last step of its transcript already handed over
        self.version = self._agy_version()
        AgyGateway.last = self

    def settings(self) -> dict:
        return {"model": self.model, "via": "agy bash", "agy": self.version, "extra": self.extra}

    @staticmethod
    def _agy_version() -> str:
        return subprocess.run(["agy", "--version"], capture_output=True, text=True, check=False).stdout.strip()

    # -- what the model is shown ------------------------------------------------------------------
    def _text(self, content) -> str:
        if isinstance(content, str):
            return content
        out = []
        for part in content:
            if part.get("type") == "text":
                out.append(part["text"])
            elif part.get("type") == "image_url":
                self.pictures += 1
                path = self.ws / f"picture_{self.pictures:03d}.jpg"
                path.write_bytes(base64.b64decode(part["image_url"]["url"].split(",", 1)[1]))
                out.append(f"  -> file {path.name}")
        return "\n".join(out)

    def _news(self, messages: list[dict]) -> str:
        """The messages after the last reply: the cell's result, and the pictures it asked for."""
        last = max((i for i, m in enumerate(messages) if m["role"] == "assistant"), default=-1)
        return "\n\n".join(self._text(m["content"]) for m in messages[last + 1:])

    # -- the session --------------------------------------------------------------------------------
    def _start(self, prompt: str) -> None:
        self.sessions += 1
        agy = str(Path(HOME / ".local/bin/agy").resolve())
        state = str(STATE)
        stored = []
        for name in STORED + STORED_FILES:  # after the bind of the state folder, so that these lie on top of it
            own = self.run_dir / "agy_state" / name
            if not (STATE / "antigravity-cli" / name).exists():
                continue
            if name in STORED:
                own.mkdir(parents=True, exist_ok=True)
            else:
                own.parent.mkdir(parents=True, exist_ok=True)
                own.touch()
            stored += ["--bind", str(own), f"{state}/antigravity-cli/{name}"]
        cmd = ["bwrap", "--ro-bind", "/", "/", "--dev-bind", "/dev", "/dev", "--proc", "/proc",
               "--tmpfs", "/tmp", "--tmpfs", str(HOME), "--bind", state, state, *stored, "--tmpfs", f"{state}/antigravity-cli/log", "--ro-bind", agy, agy,
               "--bind", str(self.ws), str(self.ws), "--unshare-pid", "--die-with-parent",
               "--chdir", str(self.ws),
               agy, "--no-server", "--model", self.model, "--input-format", "stream-json", "--output-format", "stream-json",
               "--disable-slash-commands", "--settings", json.dumps({"permissions": {"allow": ["command(./robot)"]}})]
        if self.conversation:
            cmd += ["--conversation", self.conversation]
        cmd.append("-p=")
        out = open(self.run_dir / f"agy_{self.sessions}.jsonl", "w")
        err = open(self.run_dir / f"agy_{self.sessions}.err", "w")
        (self.run_dir / f"agy_{self.sessions}_prompt.md").write_text(prompt)
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=out, stderr=err, text=True)
        self.proc.stdin.write(json.dumps({"event": "user", "message": {"role": "user", "content": prompt}}) + "\n")
        self.proc.stdin.close()

    def _events(self) -> list[dict]:
        events = []
        for path in sorted(self.run_dir.glob("agy_*.jsonl")):
            for line in path.read_text().splitlines():
                try:
                    events.append(json.loads(line))
                except ValueError:
                    pass
        return events

    # -- what the model wrote and thought -------------------------------------------------------------
    def _said(self, code: str | None = None) -> dict:
        """The model's steps since the last reply: text, thinking and tokens. With ``code``, waits until the step
        that sent this cell is in the transcript, so that thinking is never credited to the wrong reply."""
        self.conversation = self.conversation or next(
            (e["init"].get("conversation_id") for e in self._events() if e.get("init")), None) or next(
            (e["step_update"]["conversation_id"] for e in self._events() if e.get("step_update")), None)
        until = time.monotonic() + (5.0 if code is not None else 1.0)
        while True:
            steps = steps_after(self.run_dir, self.conversation, self.read.get(self.conversation, -1))
            found = code is None or any(sends(step, code) for step in steps)
            if found or time.monotonic() > until:
                break
            time.sleep(0.05)
        if not found:
            self.log({"kind": "agy_steps_late", "reply": self.replies})
            return {"text": "", "reasoning": None, "usage": {}}
        if code is not None:  # steps after the one that sent the cell belong to the next reply
            steps = steps[: next(i for i, step in enumerate(steps) if sends(step, code)) + 1]
        if steps:
            self.read[self.conversation] = steps[-1]["step_index"]
        thinking = {e["step_update"]["step_index"]: e["step_update"]["usage"].get("thinking_tokens") or 0
                    for e in self._events() if (e.get("step_update") or {}).get("usage")
                    and e["step_update"].get("conversation_id") == self.conversation}
        out = joined(steps)
        out["usage"] = {
            "prompt": sum((s.get("input_tokens") or 0) + (s.get("cache_read_tokens") or 0) for s in steps),
            "completion": sum(s.get("output_tokens") or 0 for s in steps),
            "cached": sum(s.get("cache_read_tokens") or 0 for s in steps),
            "reasoning": sum(thinking.get(s["step_index"], 0) for s in steps)}
        self.log({"kind": "agy_steps", "reply": self.replies, "steps": steps})
        return out

    def _answer(self, text: str) -> None:
        tmp = self.pending.with_suffix(".part")
        tmp.write_text(text)
        tmp.rename(self.pending.with_suffix(".answer"))
        self.pending = None

    def ask(self, messages, tools, *, deadline, stop=None, tool_choice="auto") -> Reply:
        t0 = time.monotonic()
        news = self._news(messages)
        if self.pending is not None:
            self._answer(news)
        elif self.sessions == 0:
            self._start(HOW_TO + self.extra + "\n=== MANUAL ===\n\n" + news)
        else:
            self._start(news)  # the session ended early: HexaShell's nudge goes to the same conversation
        while True:
            requests = sorted(self.box.glob("*.request"))
            if requests:
                break
            if stop is not None and stop():
                raise GatewayError("the episode is over", "stopped")
            if time.monotonic() >= deadline:
                raise GatewayError("out of time", "time")
            if self.proc.poll() is not None and not list(self.box.glob("*.request")):
                results = [e["result"] for e in self._events() if e.get("event") == "result"]
                result = results[-1] if len(results) == self.sessions else {}
                self.conversation = result.get("conversation_id") or self.conversation
                if result.get("status") != "SUCCESS" or not self.conversation:
                    raise GatewayError(f"agy ended without a result (exit {self.proc.returncode}): "
                                       f"{str(result.get('error'))[:300]}", "failing")
                said = self._said()
                return Reply(text=said["text"] or result.get("response") or "", calls=[], finish_reason="stop",
                             usage=said["usage"], reasoning=said["reasoning"], seconds=time.monotonic() - t0)
            time.sleep(0.1)
        self.pending = requests[0]
        call = json.loads(self.pending.read_text())
        self.pending.rename(self.pending.with_suffix(".taken"))
        self.replies += 1
        said = self._said(call["arguments"].get("code"))
        return Reply(text=said["text"], calls=[{"id": f"call_{self.replies}", "type": "function", "function": {
            "name": call["name"], "arguments": json.dumps(call["arguments"])}}],
            finish_reason="tool_calls", usage=said["usage"], reasoning=said["reasoning"], seconds=time.monotonic() - t0)

    def close(self) -> None:
        """HexaShell is done: tell the session, give it a moment to end, then stop it."""
        (self.box / "closed").write_text("")
        if self.pending is not None:
            self._answer("The episode is over. Stop here; no further command will run.")
        if self.proc is not None:
            try:
                self.proc.wait(timeout=45)
            except subprocess.TimeoutExpired:
                self.proc.terminate()
                self.proc.wait(timeout=15)

    def usage(self) -> dict:
        """Token counts as agy reports them, summed over the steps (a stopped session has no final count)."""
        total = {"input_tokens": 0, "output_tokens": 0, "thinking_tokens": 0, "cache_read_tokens": 0}
        steps = 0
        for event in self._events():
            use = (event.get("step_update") or {}).get("usage")
            if use:
                steps += 1
                for k in total:
                    total[k] += int(use.get(k) or 0)
        return {**total, "model_steps": steps, "sessions": self.sessions}
