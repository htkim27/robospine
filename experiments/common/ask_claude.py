"""One answer of ``claude -p`` in a given JSON form. Used to judge, summarize and look up traces, not to run episodes."""

import json
import os
import subprocess
import tempfile
import threading

MODEL, EFFORT = "claude-opus-5-6", "medium"
LIMIT, full = 0.85, threading.Event()  # the plan is shared with the user's own work: nothing starts above this


def ask(system: str, prompt: str, form: dict) -> dict:
    """{"answer", "usage", "usd"}. Raises ValueError when there is no answer in the form."""
    if full.is_set():
        raise ValueError("not started, the 5-hour limit is nearly used up")
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
    with tempfile.TemporaryDirectory() as empty:
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--effort", EFFORT, "--tools", "", "--setting-sources", "",
             "--strict-mcp-config", "--no-session-persistence", "--system-prompt", system, "--output-format",
             "stream-json", "--verbose", "--json-schema", json.dumps(form)],
            input=prompt, capture_output=True, text=True, cwd=empty, env=env, timeout=900)
    try:
        lines = [json.loads(line) for line in done.stdout.splitlines() if line.strip()]
        for line in lines:
            window = (line.get("rate_limit_info", {}).get("unifiedWindows") or {}).get("five_hour", {})
            if window.get("utilization", 0) >= LIMIT:
                full.set()
        reply = next(line for line in lines if line.get("type") == "result")
        return {"answer": reply["structured_output"], "usage": reply.get("usage"), "usd": reply.get("total_cost_usd")}
    except (ValueError, KeyError, StopIteration) as exc:
        raise ValueError((done.stdout or done.stderr)[-300:]) from exc


def form(**properties) -> dict:
    """A JSON form in which every field is required and no other is allowed."""
    return {"type": "object", "additionalProperties": False, "required": list(properties), "properties": properties}
