"""HexaShell's API client with two things added that a trace and Gemini 4 need.

- What a provider puts next to a tool call or a message (Gemini's thought signature) goes back unchanged with the
  next request. HexaShell keeps only the call's name and arguments, and Gemini 4 refuses a conversation without it.
- Thinking is asked for, and handed over in the same field whatever form it comes in. Gemini's documentation does not
  say how its OpenAI-compatible endpoint returns thinking, so the whole message is also kept in the record
  (``raw_reply`` events): nothing is lost if it comes in another form.

- OpenRouter: one provider answers every request (``provider``; no other steps in), and what a reply cost is kept.

The key is read from robospine's .env by its name (``key_from``) and goes into the request header only: not into the
environment, which the model's code cells inherit, and not into the record.
"""

from __future__ import annotations

import json
from pathlib import Path
import re

from hexashell.runtime.llm import ChatGateway

KNOWN = {"id", "type", "function", "index"}
THOUGHT = re.compile(r"\A\s*<thought>(.*?)</thought>\s*", re.S)
ENV = Path(__file__).resolve().parents[2] / ".env"


def key_from(name: str, path: Path = ENV) -> str:
    """The value of one line NAME=value of .env. Never print it."""
    for line in path.read_text().splitlines() if path.exists() else []:
        left, equals, value = line.strip().removeprefix("export ").partition("=")
        if equals and left.strip() == name and value.strip().strip("'\""):
            return value.strip().strip("'\"")
    raise SystemExit(f"no {name} in {path.name}")


class ApiGateway(ChatGateway):
    extra = ""  # added to the system prompt, as gateway_agy.py does (no outlines in this run)
    key, provider, last = "", "", None

    def __init__(self, base_url, api_key, *args, api_protocol: str = "chat", preserve_reasoning_output: bool = True,
                 **kwargs):
        super().__init__(base_url, self.key or api_key, *args, **kwargs)
        self.facts, self.spent, self.answered = {}, 0.0, set()
        ApiGateway.last = self
        self.kept: dict[str, dict] = {}  # by tool call id: the call's and the message's other fields
        self.turn = 0

    def body(self, messages, tools, tool_choice="auto"):
        out = []
        for message in messages:
            calls = message.get("tool_calls")
            if calls and any(c["id"] in self.kept for c in calls):
                extras = [self.kept.get(c["id"], {}) for c in calls]
                message = message | extras[0].get("message", {}) | {
                    "tool_calls": [c | e.get("call", {}) for c, e in zip(calls, extras)]}
            if self.extra and message["role"] == "system":
                message = message | {"content": message["content"] + "\n" + self.extra}
            out.append(message)
        body = super().body(out, tools, tool_choice)
        if "googleapis.com" in self.url:  # the effort goes with the request for thinking: they exclude each other
            level = body.pop("reasoning_effort", None)
            thinking = {"include_thoughts": True} | ({"thinking_level": level} if level else {})
            body["extra_body"] = {"google": {"thinking_config": thinking}}
        if "openrouter.ai" in self.url:
            body["reasoning"] = {"effort": body.pop("reasoning_effort", None) or "medium"}
            if self.provider:
                body["provider"] = {"order": [self.provider], "allow_fallbacks": False}
        return body

    def _post(self, payload, timeout_s):
        status, data, problem = super()._post(payload, timeout_s)
        self.facts = {}
        if isinstance(data, dict):
            self.facts = {k: data[k] for k in ("id", "model", "provider", "usage") if k in data}
            self.spent += (data.get("usage") or {}).get("cost") or 0
            if data.get("provider"):
                self.answered.add(data["provider"])
        return status, data, problem

    def usage(self) -> dict:
        """What the endpoint says about the episode as a whole; the tokens of each reply are in the record."""
        return {"cost_usd": round(self.spent, 6), "answered_by": sorted(self.answered), "provider": self.provider}

    def ask(self, messages, tools, **kwargs):
        reply = super().ask(messages, tools, **kwargs)
        self.turn += 1
        raw = reply.raw_message
        self.log({"kind": "raw_reply", "message": raw} | self.facts)
        beside = {k: v for k, v in raw.items() if k in ("extra_content", "reasoning_details")}
        for i, call in enumerate(reply.calls):
            call["id"] = call.get("id") or f"call_{self.turn}_{i}"
            extra = {k: v for k, v in call.items() if k not in KNOWN}
            if extra or beside:
                self.kept[call["id"]] = {"call": extra, "message": beside if i == 0 else {}}
        thought = THOUGHT.match(reply.text or "")
        if thought:
            reply.reasoning = "\n\n".join(t for t in (reply.reasoning, thought.group(1).strip()) if t)
            reply.text = reply.text[thought.end():]
        if reply.reasoning is not None and not isinstance(reply.reasoning, str):
            reply.reasoning = json.dumps(reply.reasoning, ensure_ascii=False)
        return reply
