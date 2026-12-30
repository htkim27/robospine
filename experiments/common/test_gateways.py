"""Tests of the adapters and the converter that need neither a model nor a simulator. Runs in HexaShell's Python:

    cd ~/dev/HexaShell && source config/env.sh && PYTHONPATH=$PWD $HEXASHELL_PYTHON -m pytest -q <this file>
"""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import subprocess
import sys
import threading
import time

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gateway_agy as G  # noqa: E402
import gateway_claude as C  # noqa: E402
from gateway_api import ApiGateway, key_from  # noqa: E402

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


# -- claude ----------------------------------------------------------------------------------------
def claude_output(*messages):
    """What claude prints for these messages: (id, blocks, counts)."""
    out = []
    for ident, blocks, (new, cached, output, thinking) in messages:
        out.append({"type": "stream_event", "event": {"type": "message_start", "message": {"id": ident}}})
        out += [{"type": "assistant", "message": {"id": ident, "content": [b], "usage": {"output_tokens": 1}}}
                for b in blocks]
        out.append({"type": "stream_event", "event": {"type": "message_delta", "usage": {
            "input_tokens": 2, "cache_creation_input_tokens": new - 2, "cache_read_input_tokens": cached,
            "output_tokens": output, "output_tokens_details": {"thinking_tokens": thinking}}}})
    return "".join(json.dumps(e) + "\n" for e in out)


def cell(code):
    return {"type": "tool_use", "name": "mcp__robot__python", "input": {"code": code}}


@pytest.fixture
def claude(tmp_path, monkeypatch):
    monkeypatch.setattr(C.ClaudeGateway, "run_dir", tmp_path, raising=False)
    log = []
    gateway = C.ClaudeGateway(log=log.append)
    gateway.logged = log
    return gateway


def test_claude_steps_go_to_the_reply_that_made_the_call(claude):
    claude.out.write_text(claude_output(
        ("m1", [{"type": "thinking", "thinking": "I look."}, {"type": "text", "text": "Go."}, cell("a"), cell("b")],
         (100, 50, 30, 10)), ("m2", [cell("a")], (20, 150, 5, 0))))
    first, second, third = (claude._new_steps(code, "python") for code in "aba")
    assert (first["reasoning"], first["text"]) == ("I look.", "Go.")
    assert first["usage"] == {"prompt": 150, "completion": 30, "cached": 50, "reasoning": 10}
    assert second["usage"]["prompt"] == 0 and second["reasoning"] is None  # the same message, counted once
    assert third["usage"]["prompt"] == 170
    assert claude.usage()["input_tokens"] == 120 and claude.usage()["cache_read_tokens"] == 200


def test_claude_server_passes_calls_and_pictures(tmp_path):
    (tmp_path / ".box").mkdir()
    (tmp_path / "server.py").write_text(C.SERVER)
    (tmp_path / ".box" / "tools.json").write_text(json.dumps([{"name": "python", "inputSchema": {"type": "object"}}]))
    proc = subprocess.Popen([sys.executable, "-I", str(tmp_path / "server.py")], stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, text=True)

    def send(ident, method, **params):
        proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": ident, "method": method, "params": params}) + "\n")
        proc.stdin.flush()

    send(1, "initialize", protocolVersion="2025-06-18")
    assert json.loads(proc.stdout.readline())["result"]["serverInfo"]["name"] == "robot"
    send(2, "tools/list")
    assert json.loads(proc.stdout.readline())["result"]["tools"][0]["name"] == "python"
    send(3, "tools/call", name="python", arguments={"code": "x"})
    until = time.monotonic() + 5
    while not (found := list((tmp_path / ".box").glob("*.request"))) and time.monotonic() < until:
        time.sleep(0.02)
    assert json.loads(found[0].read_text()) == {"name": "python", "arguments": {"code": "x"}}
    content = C.blocks_of([{"type": "text", "text": "ok"},
                           {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64,QUJD"}}], "mcp")
    found[0].with_suffix(".answer").write_text(json.dumps(content))
    assert json.loads(proc.stdout.readline())["result"]["content"] == [
        {"type": "text", "text": "ok"}, {"type": "image", "data": "QUJD", "mimeType": "image/jpeg"}]
    proc.stdin.close()
    proc.wait(timeout=5)


def test_claude_does_not_start_when_the_sign_in_runs_out(claude, tmp_path, monkeypatch):
    sign_in = tmp_path / "sign_in.json"
    sign_in.write_text(json.dumps({"claudeAiOauth": {"expiresAt": (time.time() + 600) * 1000}}))
    monkeypatch.setattr(C, "SIGN_IN", sign_in)
    with pytest.raises(C.GatewayError, match="renewed"):
        ask(claude, [{"role": "system", "content": "m"}, {"role": "user", "content": "go"}])


def test_the_key_is_read_by_name(tmp_path):
    env = tmp_path / ".env"
    env.write_text("OTHER=1\nexport OPENROUTER_KEY='abc=d'\n")
    assert key_from("OPENROUTER_KEY", env) == "abc=d"
    with pytest.raises(SystemExit) as failed:
        key_from("MISSING", env)
    assert "abc" not in str(failed.value)


def test_openrouter_gets_one_provider_and_its_details_back(monkeypatch):
    monkeypatch.setattr(ApiGateway, "key", "secret")
    monkeypatch.setattr(ApiGateway, "provider", "google-vertex/global")
    events = []
    gateway = ApiGateway("https://openrouter.ai/api/v1", "unused", "m", reasoning_effort="low", stream=False,
                         log=events.append)
    details = [{"type": "reasoning.encrypted", "data": "S1", "id": "c1", "index": 0}]
    reply = answer(content=None, reasoning="why", reasoning_details=details, tool_calls=[
        {"id": "c1", "type": "function", "index": 0, "function": {"name": "python", "arguments": "{}"}}])
    reply |= {"provider": "Google", "model": "m-1"}
    reply["usage"]["cost"] = 0.25
    monkeypatch.setattr("gateway_api.ChatGateway._post", lambda *a: (200, reply, None))
    got = gateway.ask([{"role": "user", "content": "x"}], TOOLS, deadline=time.monotonic() + 9)
    assert got.reasoning == "why" and gateway.usage() == {
        "cost_usd": 0.25, "answered_by": ["Google"], "provider": "google-vertex/global"}
    body = gateway.body([{"role": "assistant", "content": None, "tool_calls": [
        {"id": "c1", "type": "function", "function": {"name": "python", "arguments": "{}"}}]}], TOOLS)
    assert body["messages"][0]["reasoning_details"] == details
    assert body["reasoning"] == {"effort": "low"} and "reasoning_effort" not in body
    assert body["provider"] == {"order": ["google-vertex/global"], "allow_fallbacks": False}
    assert gateway._http.headers["Authorization"] == "Bearer secret" and "secret" not in json.dumps(events)
