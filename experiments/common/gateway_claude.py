"""HexaShell's model client, answered by a ``claude -p`` session (Claude Code, signed in with a Claude plan).

HexaShell stays unmodified: :class:`ClaudeGateway` takes the place of its API client. It starts one ``claude -p``
session whose only tools are HexaShell's own two, ``python`` and ``finish``, with the descriptions HexaShell gives them.
They are served by a small MCP server (``SERVER`` below) that passes each call to this process through files and returns
what the cell printed, with its pictures. HexaShell still runs the cells in its own sandbox, enforces the limits, checks
success and writes the record.

Every reply is handed over as the API clients do it: text, thinking (the provider's summary) and token counts, all read
from the session's own output.

The session runs inside bubblewrap with an empty home folder, and has neither a shell nor a file tool: it cannot read
HexaShell, the benchmark's code or earlier runs. Of the Claude Code state only the sign-in is there, read-only. A
session that renewed the sign-in could not save it, which would sign the user out; so none starts shortly before the
renewal is due, and one that is still running then is stopped (the run counts as a system error and is repeated).
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import time

from hexashell.runtime.llm import GatewayError, Reply

HOME = Path.home()
SIGN_IN = HOME / ".claude" / ".credentials.json"
START_LEFT, STOP_LEFT = 30 * 60, 10 * 60  # seconds before the sign-in ends: no new session; stop a running one
OVER = "The episode is over. Stop here; no further call will run."
NAMES = {"python": "mcp__robot__python", "finish": "mcp__robot__finish"}

NOTE = """
Setup of this run: the tool `python` of the manual is named `mcp__robot__python` here, and `finish` is
`mcp__robot__finish`. Make one call at a time and wait for its result. Pictures come back with the result of the call.
Keep going, one cell after another, until a result says that the episode is over. Do not stop to report or ask.
"""

SERVER = '''"""MCP server with HexaShell's tools: a call becomes a file in .box, the answer comes back as a file."""
import json, os, sys, threading, time
box = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".box")
lock, count = threading.Lock(), [0]

def send(ident, **body):
    with lock:
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": ident, **body}) + "\\n")
        sys.stdout.flush()

def call(ident, params, name):
    path = os.path.join(box, name)
    with open(path + ".tmp", "w") as f:
        json.dump({"name": params["name"], "arguments": params.get("arguments") or {}}, f)
    os.rename(path + ".tmp", path + ".request")
    while not os.path.exists(path + ".answer"):
        if os.path.exists(os.path.join(box, "closed")) and os.path.exists(path + ".request"):
            return send(ident, result={"content": [{"type": "text", "text": "OVER"}]})
        time.sleep(0.05)
    with open(path + ".answer") as f:
        send(ident, result={"content": json.load(f)})

for line in sys.stdin:
    message = json.loads(line)
    method, ident = message.get("method"), message.get("id")
    if ident is None:
        continue
    if method == "initialize":
        send(ident, result={"protocolVersion": message["params"]["protocolVersion"], "capabilities": {"tools": {}},
                            "serverInfo": {"name": "robot", "version": "1"}})
    elif method == "tools/list":
        with open(os.path.join(box, "tools.json")) as f:
            send(ident, result={"tools": json.load(f)})
    elif method == "tools/call":
        count[0] += 1
        threading.Thread(target=call, args=(ident, message["params"], "%05d" % count[0]), daemon=True).start()
    elif method == "ping":
        send(ident, result={})
    else:
        send(ident, error={"code": -32601, "message": "not supported"})
'''.replace('"OVER"', json.dumps(OVER))


def sign_in_left() -> float:
    """Seconds until Claude Code's sign-in must be renewed (a session outside does that by itself when it is used)."""
    return json.loads(SIGN_IN.read_text())["claudeAiOauth"]["expiresAt"] / 1000 - time.time()


def blocks_of(content, kind: str) -> list[dict]:
    """HexaShell's message content as the blocks of the Messages API (``api``) or of an MCP result (``mcp``)."""
    if isinstance(content, str):
        return [{"type": "text", "text": content}] if content.strip() else []
    out = []
    for part in content:
        if part.get("type") == "text":
            out.append({"type": "text", "text": part["text"]})
        elif part.get("type") == "image_url":
            head, data = part["image_url"]["url"].split(",", 1)
            mime = head.removeprefix("data:").split(";")[0]
            out.append({"type": "image", "data": data, "mimeType": mime} if kind == "mcp" else
                       {"type": "image", "source": {"type": "base64", "media_type": mime, "data": data}})
    return out


def read_events(path: Path) -> list[dict]:
    events = []
    for line in path.read_text().splitlines() if path.exists() else []:
        try:
            events.append(json.loads(line))
        except ValueError:  # the line being written
            pass
    return events


def steps_of(events: list[dict]) -> list[dict]:
    """The model's output in order, one entry per block, each with its message's id."""
    return [{"message": e["message"]["id"], **block} for e in events if e.get("type") == "assistant"
            and not e.get("parent_tool_use_id") for block in e["message"]["content"]]


def usage_of(events: list[dict]) -> dict[str, dict]:
    """The final token counts of every message (the counts in the messages themselves are only the first ones)."""
    out, current = {}, None
    for e in events:
        inner = e.get("event") or {} if e.get("type") == "stream_event" else {}
        if inner.get("type") == "message_start":
            current = inner["message"]["id"]
        elif inner.get("type") == "message_delta" and current:
            u = inner.get("usage") or {}
            new = (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0)
            cached = u.get("cache_read_input_tokens") or 0
            out[current] = {"prompt": new + cached, "completion": u.get("output_tokens") or 0, "cached": cached,
                            "reasoning": (u.get("output_tokens_details") or {}).get("thinking_tokens") or 0}
    return out


def joined(steps: list[dict]) -> dict:
    return {"text": "\n\n".join(s["text"].strip() for s in steps if s["type"] == "text" and s["text"].strip()),
            "reasoning": "\n\n".join(s["thinking"].strip() for s in steps
                                     if s["type"] == "thinking" and s["thinking"].strip()) or None}


def limits(events: list[dict]) -> dict:
    """The plan's limits as last reported: {"five_hour" / "seven_day": {"utilization", "resetsAt", "status"}}."""
    found = [e["rate_limit_info"] for e in events if e.get("type") == "rate_limit_event"]
    return (found[-1].get("unifiedWindows") or {}) if found else {}


class ClaudeGateway:
    """HexaShell's model client, answered by the calls a claude session makes."""

    model = "claude-opus-5-6"
    effort = "low"
    run_dir: Path
    extra = ""
    last: "ClaudeGateway | None" = None

    def __init__(self, *args, log=None, **kwargs):
        self.log = log or (lambda event: None)
        self.lost_s = 0.0
        self.ws = self.run_dir / "ws"
        self.box = self.ws / ".box"
        self.box.mkdir(parents=True)
        self.out = self.run_dir / "claude.jsonl"
        self.proc: subprocess.Popen | None = None
        self.pending: Path | None = None
        self.said = 0       # blocks of the output already handed over
        self.counted: set[str] = set()  # messages whose tokens were handed over
        self.results = 0    # finished answers (the session waits for a new message after each)
        self.replies = 0
        self.program = Path(shutil.which("claude") or HOME / ".local/bin/claude").resolve()
        self.version = subprocess.run([str(self.program), "--version"], capture_output=True, text=True,
                                      check=False).stdout.split(" ")[0].strip()
        ClaudeGateway.last = self

    def settings(self) -> dict:
        return {"model": self.model, "effort": self.effort, "via": "claude -p", "claude": self.version,
                "extra": self.extra}

    # -- the session --------------------------------------------------------------------------------
    def _command(self) -> list[str]:
        home, ws = str(HOME), str(self.ws)
        server = {"mcpServers": {"robot": {"command": "/usr/bin/python3", "args": ["-I", f"{ws}/server.py"]}}}
        settings = {"showThinkingSummaries": True}
        env = {"HOME": home, "PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "USER": os.environ.get("USER", "user"),
               "DISABLE_AUTOUPDATER": "1", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "ENABLE_TOOL_SEARCH": "false",
               "MCP_TOOL_TIMEOUT": "7200000", "MAX_MCP_OUTPUT_TOKENS": "200000"}
        return ["bwrap", "--ro-bind", "/", "/", "--dev-bind", "/dev", "/dev", "--proc", "/proc", "--tmpfs", "/tmp",
                "--tmpfs", home, "--ro-bind", str(SIGN_IN), str(SIGN_IN), "--ro-bind", str(self.program),
                str(self.program), "--bind", ws, ws, "--unshare-pid", "--die-with-parent", "--chdir", ws, "--clearenv",
                *[part for name, value in env.items() for part in ("--setenv", name, value)],
                str(self.program), "-p", "--model", self.model, "--effort", self.effort,
                "--input-format", "stream-json", "--output-format", "stream-json", "--verbose",
                "--include-partial-messages", "--system-prompt-file", f"{ws}/system.md", "--tools", "",
                "--mcp-config", json.dumps(server), "--strict-mcp-config", "--allowedTools", *NAMES.values(),
                "--setting-sources", "", "--settings", json.dumps(settings), "--disable-slash-commands",
                "--no-session-persistence"]

    def _start(self, messages: list[dict], tools: list[dict]) -> None:
        try:
            left = sign_in_left()
        except (OSError, KeyError, ValueError) as exc:
            raise GatewayError(f"no sign-in of Claude Code ({type(exc).__name__}): run `claude` once", "failing") from exc
        if left < START_LEFT:
            raise GatewayError(f"the sign-in of Claude Code must be renewed in {left / 60:.0f} min: too late to start",
                               "failing")
        self.sign_in_until = time.monotonic() + left - STOP_LEFT
        system = "\n\n".join(b["text"] for m in messages if m["role"] == "system" for b in blocks_of(m["content"], "api"))
        (self.ws / "system.md").write_text(system + "\n" + NOTE + self.extra)
        (self.run_dir / "before_system.md").write_text(NOTE + self.extra)
        (self.ws / "server.py").write_text(SERVER)
        (self.box / "tools.json").write_text(json.dumps(
            [{"name": t["function"]["name"], "description": t["function"].get("description", ""),
              "inputSchema": t["function"].get("parameters") or {"type": "object"}} for t in tools]))
        self.proc = subprocess.Popen(self._command(), stdin=subprocess.PIPE, stdout=self.out.open("w"),
                                     stderr=(self.run_dir / "claude.err").open("w"), text=True)
        self._write([b for m in messages if m["role"] == "user" for b in blocks_of(m["content"], "api")])

    def _write(self, content: list[dict]) -> None:
        try:
            self.proc.stdin.write(json.dumps({"type": "user", "message": {"role": "user", "content": content}}) + "\n")
            self.proc.stdin.flush()
        except OSError as exc:
            raise GatewayError(f"claude has ended: {self._error()}", "failing") from exc

    def _error(self) -> str:
        return (self.run_dir / "claude.err").read_text().strip()[-300:]

    # -- what the model wrote and thought -------------------------------------------------------------
    def _new_steps(self, code: str | None = None, call: str | None = None) -> dict:
        """The model's blocks since the last reply. With ``call``, up to the block that made this call: waits until it
        and its message's token counts are in the output, so that nothing is credited to the wrong reply."""
        until = time.monotonic() + 5.0
        while True:
            events = read_events(self.out)
            steps, usage = steps_of(events)[self.said:], usage_of(events)
            at = next((i for i, s in enumerate(steps) if s["type"] == "tool_use" and s["name"] == NAMES.get(call)
                       and (code is None or s["input"].get("code") == code)), None)
            taken = steps if call is None else steps[: at + 1] if at is not None else []
            complete = (call is None or at is not None) and all(s["message"] in usage for s in taken)
            if complete or time.monotonic() > until:
                break
            time.sleep(0.05)
        if not complete:
            self.log({"kind": "claude_steps_late", "reply": self.replies})
        self.said += len(taken)
        new = [m for m in dict.fromkeys(s["message"] for s in taken) if m not in self.counted and m in usage]
        self.counted.update(new)
        total = {k: sum(usage[m][k] for m in new) for k in ("prompt", "completion", "cached", "reasoning")}
        if taken:
            self.log({"kind": "claude_steps", "reply": self.replies, "steps": taken})
        return joined(taken) | {"usage": total}

    def _answer(self, content: list[dict]) -> None:
        tmp = self.pending.with_suffix(".part")
        tmp.write_text(json.dumps(content or [{"type": "text", "text": "(no output)"}]))
        tmp.rename(self.pending.with_suffix(".answer"))
        self.pending = None

    def ask(self, messages, tools, *, deadline, stop=None, tool_choice="auto") -> Reply:
        t0 = time.monotonic()
        last = max((i for i, m in enumerate(messages) if m["role"] == "assistant"), default=-1)
        if self.proc is None:
            self._start(messages, tools)
        elif self.pending is not None:
            self._answer([b for m in messages[last + 1:] for b in blocks_of(m["content"], "mcp")])
        else:  # the model stopped calling: HexaShell's nudge goes to the same session
            self._write([b for m in messages[last + 1:] for b in blocks_of(m["content"], "api")])
        while not (requests := sorted(self.box.glob("*.request"))):
            if stop is not None and stop():
                raise GatewayError("the episode is over", "stopped")
            if time.monotonic() >= deadline:
                raise GatewayError("out of time", "time")
            if time.monotonic() >= self.sign_in_until:
                self.proc.kill()
                raise GatewayError("stopped before the sign-in of Claude Code is renewed", "failing")
            results = [e for e in read_events(self.out) if e.get("type") == "result"]
            if len(results) > self.results:
                self.results = len(results)
                if results[-1].get("is_error") or results[-1].get("subtype") != "success":
                    raise GatewayError(f"claude: {str(results[-1].get('result') or results[-1].get('subtype'))[:300]}",
                                       "failing")
                self.replies += 1
                said = self._new_steps()
                return Reply(text=said["text"] or results[-1].get("result") or "", calls=[], finish_reason="stop",
                             usage=said["usage"], reasoning=said["reasoning"], seconds=time.monotonic() - t0)
            if self.proc.poll() is not None:
                raise GatewayError(f"claude ended (exit {self.proc.returncode}): {self._error()}", "failing")
            time.sleep(0.1)
        self.pending = requests[0].with_suffix(".taken")
        requests[0].rename(self.pending)
        call = json.loads(self.pending.read_text())
        self.replies += 1
        said = self._new_steps(call["arguments"].get("code"), call["name"])
        return Reply(text=said["text"], calls=[{"id": f"call_{self.replies}", "type": "function", "function": {
            "name": call["name"], "arguments": json.dumps(call["arguments"])}}],
            finish_reason="tool_calls", usage=said["usage"], reasoning=said["reasoning"], seconds=time.monotonic() - t0)

    def close(self) -> None:
        """HexaShell is done: tell the session, give it a moment to end, then stop it."""
        (self.box / "closed").write_text("")
        if self.pending is not None:
            self._answer([{"type": "text", "text": OVER}])
        if self.proc is None:
            return
        try:
            self.proc.stdin.close()
            self.proc.wait(timeout=45)
        except (OSError, subprocess.TimeoutExpired):
            self.proc.terminate()
            self.proc.wait(timeout=15)
        steps = steps_of(read_events(self.out))[self.said:]
        said = joined(steps)
        if said["text"] or said["reasoning"]:
            (self.run_dir / "closing.json").write_text(json.dumps(
                {"text": said["text"], "thinking": said["reasoning"], "steps": steps}, ensure_ascii=False))

    def usage(self) -> dict:
        """Token counts summed over the messages, the price Claude Code gives for them, and what is left of the plan."""
        events = read_events(self.out)
        parts = usage_of(events).values()
        results = [e for e in events if e.get("type") == "result"]
        return {"input_tokens": sum(p["prompt"] - p["cached"] for p in parts),
                "output_tokens": sum(p["completion"] for p in parts),
                "thinking_tokens": sum(p["reasoning"] for p in parts),
                "cache_read_tokens": sum(p["cached"] for p in parts), "model_steps": len(parts),
                "list_price_usd": results[-1].get("total_cost_usd") if results else None,
                "by_model": results[-1].get("modelUsage") if results else None, "limits": limits(events)}
