"""Tests of the adapters and the converter that need neither a model nor a simulator. Runs in HexaShell's Python:

    cd ~/dev/HexaShell && source config/env.sh && PYTHONPATH=$PWD $HEXASHELL_PYTHON -m pytest -q <this file>
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import sys
import threading
import time

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gateway_agy as G  # noqa: E402
from gateway_api import ApiGateway  # noqa: E402

TOOLS = [{"type": "function", "function": {"name": "python", "parameters": {}}}]


@pytest.fixture
def server():
    """A stand-in endpoint: refuses a conversation whose earlier tool calls came back without their signature."""
    seen, replies = [], []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):  # noqa: N802
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            seen.append(body)
            calls = [c for m in body["messages"] for c in m.get("tool_calls") or []]
            bad = [c for c in calls if (c.get("extra_content") or {}).get("google", {}).get("thought_signature") != "S1"]
            status, out = (400, {"error": "missing a thought_signature"}) if bad else (200, replies.pop(0))
            data = json.dumps(out).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *args):
            pass

    httpd = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}", seen, replies
    httpd.shutdown()


def answer(**message):
    return {"choices": [{"message": message, "finish_reason": "stop"}],
            "usage": {"prompt_tokens": 100, "completion_tokens": 20, "prompt_tokens_details": {"cached_tokens": 60}}}


def call(signature="S1"):
    return {"id": "c1", "type": "function", "function": {"name": "python", "arguments": "{}"},
            "extra_content": {"google": {"thought_signature": signature}}}


def ask(gateway, messages):
    return gateway.ask(messages, TOOLS, deadline=time.monotonic() + 30)


def test_signature_goes_back(server):
    url, seen, replies = server
    replies += [answer(content="", tool_calls=[call()]), answer(content="done")]
    log = []
    gateway = ApiGateway(url, "k", "m", stream=False, reasoning_effort="low", log=log.append)
    first = ask(gateway, [{"role": "user", "content": "go"}])
    kept = {k: first.calls[0][k] for k in ("id", "type", "function")}  # what HexaShell keeps of a call
    second = ask(gateway, [{"role": "user", "content": "go"}, {"role": "assistant", "content": "", "tool_calls": [kept]},
                           {"role": "tool", "tool_call_id": "c1", "content": "ok"}])
    assert second.text == "done"
    assert first.usage == {"prompt": 100, "completion": 20, "cached": 60, "reasoning": 0}
    assert [e["kind"] for e in log].count("raw_reply") == 2


@pytest.mark.parametrize("message", [{"content": "<thought>I look.</thought>Now go."},
                                     {"content": "Now go.", "reasoning_content": "I look."},
                                     {"content": "Now go.", "reasoning": "I look."}])
def test_thinking_in_one_field(server, message):
    url, _, replies = server
    replies.append(answer(**message))
    reply = ask(ApiGateway(url, "k", "m", stream=False), [{"role": "user", "content": "go"}])
    assert (reply.text, reply.reasoning) == ("Now go.", "I look.")


def test_gemini_asks_for_thinking():
    body = ApiGateway("https://generativelanguage.googleapis.com/v1beta/openai", "k", "m", stream=False,
                      reasoning_effort="low").body([{"role": "user", "content": "x"}], TOOLS)
    assert "reasoning_effort" not in body
    assert body["extra_body"]["google"]["thinking_config"] == {"include_thoughts": True, "thinking_level": "low"}
    other = ApiGateway("https://example.com/v1", "k", "m", stream=False, reasoning_effort="low").body([], TOOLS)
    assert other["reasoning_effort"] == "low" and "extra_body" not in other


def step(index, thinking="", text="", code=None, **tokens):
    out = {"step_index": index, "type": "PLANNER_RESPONSE", "thinking": thinking, "content": text, **tokens}
    if code is not None:
        out["tool_calls"] = [{"name": "run_command", "args": {"CommandLine": f"./robot <<'EOF'\n{code}\nEOF"}}]
    return out


def test_agy_steps_belong_to_their_reply(tmp_path, monkeypatch):
    monkeypatch.setattr(G.AgyGateway, "_agy_version", staticmethod(lambda: "test"))
    G.AgyGateway.run_dir = tmp_path
    gateway = G.AgyGateway()
    log = tmp_path / "agy_state/brain/C/.system_generated/logs"
    log.mkdir(parents=True)
    update = {"conversation_id": "C", "step_index": 1, "usage": {"thinking_tokens": 7}}
    (tmp_path / "agy_1.jsonl").write_text(json.dumps({"event": "step_update", "step_update": update}) + "\n")
    path = log / "transcript_full.jsonl"

    def write(*steps):
        with path.open("a") as f:
            f.writelines(json.dumps(s) + "\n" for s in steps)

    write(step(1, "look first", input_tokens=10, cache_read_tokens=5, output_tokens=3), step(3, "then move", code="a = 1"),
          step(5, "for the next reply"))
    first = gateway._said("a = 1\n")
    assert first["reasoning"] == "look first\n\nthen move"
    assert first["usage"] == {"prompt": 15, "completion": 3, "cached": 5, "reasoning": 7}
    # the step that sent the cell is written a little later than the cell arrives
    threading.Timer(0.3, write, [step(7, "late", "I grasp now.", code="b = 2")]).start()
    second = gateway._said("b = 2")
    assert (second["reasoning"], second["text"]) == ("for the next reply\n\nlate", "I grasp now.")
