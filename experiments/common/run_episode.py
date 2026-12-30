"""Play one HexaShell benchmark episode and keep everything about it in one folder.

``--via agy``: an ``agy`` session answers (gateway_agy.py). ``--via claude``: a ``claude -p`` session answers
(gateway_claude.py). ``--via api``: an OpenAI-compatible endpoint answers (gateway_api.py). HexaShell and the record are
the same for all; make_trace.py turns the record into ``trace.json``.

    experiments/exp run E01_02         # the usual way: it calls this file with the experiment's settings
"""

from __future__ import annotations

import argparse
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import threading
import time

from hexashell.benches import run as bench_run
from hexashell.benches.robocasa import session as casa_session
from hexashell.runtime import episode as hexa_episode

from gateway_agy import NO_SAM3, AgyGateway
from gateway_api import ApiGateway, key_from
from gateway_claude import ClaudeGateway


class NoOutlines(BaseHTTPRequestHandler):
    """Stands in for the SAM 3 service: healthy, so that stereo geometry works, but it refuses every outline."""

    def _send(self, status: int, body: dict) -> None:
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:  # noqa: N802
        self._send(200, {"ok": True, "stub": "no outlines"})

    def do_POST(self) -> None:  # noqa: N802
        self.rfile.read(int(self.headers.get("Content-Length") or 0))
        self._send(501, {"error": "outlines are not available in this run; use robot.to_world with pixels"})

    def log_message(self, *args) -> None:
        pass


#: how an episode can end without the harness or the model's service having failed
ENDS = {"episode_over", "turn_limit", "time_limit", "no_tool_call", "finish"}


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def outcome(run_dir: Path) -> dict:
    """What HexaShell wrote about the episode. ``status`` is ``ok`` when the result counts (success or not) and
    ``error`` when the simulator, HexaShell or the model's service failed."""
    out = {"status": "error"}
    for path in (run_dir / "record").glob("*/result.json"):
        result = json.loads(path.read_text())
        out |= {k: result.get(k) for k in ("success", "end", "step", "step_limit", "turns", "cells", "seconds", "open_s",
                                           "robot_calls", "errors", "seed_set", "instruction", "tokens")}
        if out["end"] in ENDS and not (result.get("verdict") or {}).get("failure"):
            out["status"] = "ok"
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--run-dir", type=Path, required=True, help="a new folder for everything this run writes")
    ap.add_argument("--meta", default="{}", help="JSON that goes into run.json (experiment, condition, commits)")
    ap.add_argument("--task", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--via", choices=("agy", "claude", "api"), default="agy")
    ap.add_argument("--model", required=True, help="without the effort: gemini-4-neon")
    ap.add_argument("--effort", default="low")
    ap.add_argument("--api-base", default=None, help="for --via api")
    ap.add_argument("--api-key-name", default=None, help="for --via api: the name of the key's line in robospine's .env")
    ap.add_argument("--api-provider", default="", help="for OpenRouter: the only provider that may answer")
    ap.add_argument("--turns", type=int, default=None, help="cells allowed (default: HexaShell's limit)")
    ap.add_argument("--minutes", type=float, default=120)
    ap.add_argument("--sam3-url", default=None, help="a running SAM 3 service; without it outlines are off")
    ap.add_argument("--script", type=Path, default=None, help="replay the cells of this file instead of asking a model")
    ap.add_argument("--notes", type=Path, default=None, help="experience: this text goes into the task card, whole and "
                    "unchanged, under HexaShell's heading \"Notes for this task\"")
    ap.add_argument("--set", action="append", default=[], metavar="NAME=VALUE", help="a HexaShell setting")
    args = ap.parse_args()

    run_dir = args.run_dir.resolve()
    run_dir.mkdir(parents=True)
    info = json.loads(args.meta) | {"task": args.task, "seed": args.seed, "model": args.model,
                                    "effort": args.effort, "via": args.via,
                                    "sam3": bool(args.sam3_url), "turn_limit": args.turns, "minutes": args.minutes,
                                    "set": args.set, "started": now(), "status": "running",
                                    "pid": os.getpid()}
    if args.script:
        info["replay_of"] = args.script.name
    notes = args.notes.read_text(encoding="utf-8").strip() if args.notes else None
    if args.notes:
        info["notes"] = {"file": args.notes.name, "sha256": hashlib.sha256(args.notes.read_bytes()).hexdigest(),
                         "characters": len(notes)}

    def save() -> None:
        (run_dir / "run.json").write_text(json.dumps(info, indent=1, ensure_ascii=False) + "\n")

    save()
    # every control step is recorded by the simulator's process (sim_recorder.py)
    os.environ["RUA_BENCH_PYTHON"] = os.environ["HEXASHELL_ROBOCASA_PYTHON"]
    os.environ["RUA_SIM_RECORD"] = str(run_dir / "sim")
    sets = {"budget_s": args.minutes * 60, "model": args.model, "reasoning_effort": args.effort}
    # nothing is dropped from the context or summed up, whoever answers: agy and claude keep their own, and over the API
    # the start of every request stays the same, so that the provider's cache holds
    sets |= {"context_window": 0, "images_max": 0}
    if notes:  # HexaShell reads its own task skills at this place; they are off in our experiments
        casa_session.skill = lambda task: notes
        sets["skills"] = "true"
    if args.turns:
        sets["max_turns"] = args.turns
    if args.sam3_url:
        sets["sam3_url"] = args.sam3_url
    else:
        stub = ThreadingHTTPServer(("127.0.0.1", 0), NoOutlines)
        threading.Thread(target=stub.serve_forever, daemon=True).start()
        sets["sam3_url"] = f"http://127.0.0.1:{stub.server_port}"
        AgyGateway.extra = ApiGateway.extra = ClaudeGateway.extra = NO_SAM3
    if args.script:
        sets["script"] = args.script.resolve()
    elif args.via == "agy":
        AgyGateway.model, AgyGateway.run_dir = f"{args.model}-{args.effort}", run_dir
        hexa_episode.Gateway = AgyGateway
    elif args.via == "claude":
        ClaudeGateway.model, ClaudeGateway.effort, ClaudeGateway.run_dir = args.model, args.effort, run_dir
        hexa_episode.Gateway = ClaudeGateway
    else:
        if not args.api_base:
            ap.error("--via api needs --api-base")
        sets |= {"api": "openai", "api_base": args.api_base, "stream": "false"}
        ApiGateway.key, ApiGateway.provider = key_from(args.api_key_name) if args.api_key_name else "", args.api_provider
        hexa_episode.Gateway = ApiGateway
    if args.via != "api" or args.script or args.api_key_name:  # HexaShell asks for a key; none, or ours, is used
        os.environ["OPENAI_API_KEY"] = "unused"
    argv = ["--bench", "robocasa", "--task", args.task, "--seed", str(args.seed), "--out", str(run_dir / "record"),
            "--python", str(Path(__file__).resolve().parent / "sim_python")]
    for item in [f"{name}={value}" for name, value in sets.items()] + args.set:
        argv += ["--set", item]
    try:
        bench_run.main(argv)
    except (Exception, SystemExit) as exc:  # the run stays on disk whatever happened
        if not (isinstance(exc, SystemExit) and exc.code in (None, 0)):
            info["exception"] = f"{type(exc).__name__}: {exc}"[:500]
    except KeyboardInterrupt:
        info["exception"] = "interrupted"
    info |= outcome(run_dir)
    if info.get("exception"):
        info["status"] = "error"
    if AgyGateway.last is not None:
        info["agy"] = AgyGateway.last.usage()
        info["agy_version"] = AgyGateway.last.version
    if ApiGateway.last is not None:
        info["api"] = ApiGateway.last.usage()
    if ClaudeGateway.last is not None:
        info["claude"] = ClaudeGateway.last.usage()
        info["claude_version"] = ClaudeGateway.last.version
    info["ended"] = now()
    save()
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
