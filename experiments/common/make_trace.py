"""Turn a finished run into ``trace.json`` (everything) and ``trace.md`` (the same story as text).

    make_trace.py <run folder>

One format for every way of running a model: the input is HexaShell's record, which the adapters fill alike. Nothing is
chosen or commented on: what the model was given, wrote, thought and ran, what came back, every motion, every step's
state. What a run does not have is named in ``missing`` instead of being left out silently.

``trace.md`` leaves out only what is the same in every run or was not visible to the model: the manual, the per-step
states, the motion log, token counts and times.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys

FORMAT = 1
STEPS = ("agy_steps", "claude_steps", "raw_reply", "request")  # what the adapters log of a reply
CAPTION = re.compile(r"\[picture (\d+): (.*?)\]\s*$", re.S)


def lines(path: Path) -> list[dict]:
    out = []
    for line in path.read_text().splitlines() if path.exists() else []:
        try:
            out.append(json.loads(line))
        except ValueError:  # the last line of an interrupted run
            pass
    return out


def plain(content) -> str:
    if isinstance(content, str):
        return content
    return "\n".join(p.get("text", "") if p.get("type") == "text" else f"[picture {p.get('number')}]" for p in content)


def pictures_of(content) -> list[dict]:
    """The pictures of a message, each with the caption before it."""
    out, caption = [], None
    for part in content if isinstance(content, list) else []:
        if part.get("type") == "text":
            found = CAPTION.search(part["text"])
            caption = found.group(2) if found else None
        elif part.get("type") == "picture":
            out.append({"number": part["number"], "caption": caption, "file": part.get("file")})
    return out


def messages_of(record: Path, events: list[dict] | None = None) -> list[dict]:
    """The conversation, with the parts that a summary replaced later put back."""
    out = []
    if events is None:
        events = lines(record / "events.jsonl")
    # A failed attempt reuses the same snapshot number. Only the last attempt describes the file on disk.
    sizes = {e["number"]: e.get("messages") for e in events if e.get("kind") == "compaction" and "number" in e}
    files = {int(p.stem.rsplit("_", 1)[1]): p for p in record.glob("transcript_before_compaction_*.json")}
    prefix = 0
    for number, path in [*sorted(files.items()), (None, record / "transcript.json")]:
        if not path.exists():
            continue
        data = json.loads(path.read_text())
        messages = data if isinstance(data, list) else data["messages"]
        if prefix is None:  # older or interrupted records without a post-compaction size
            out.extend(m for m in messages if m not in out)
        else:
            # HexaShell keeps the head, then a summary or notice, then possibly old replies with blocks removed.
            # Everything after that prefix is new, even if a reply or nudge is identical to an earlier one.
            for message in messages[:prefix]:
                if message["role"] == "assistant":
                    break
                if message not in out:
                    out.append(message)
            out.extend(messages[prefix:])
        size = sizes.get(number)
        prefix = size[1] if size and len(size) == 2 else None
    return out


def agy_opened(run: Path) -> set[int] | None:
    """The numbers of the pictures that an agy session opened; None for another kind of run."""
    logs = sorted(run.glob("agy_[0-9].jsonl"))
    if not logs:
        return None
    text = "".join(p.read_text() for p in logs)
    return {int(n) for n in re.findall(r'"read_file","parameters":\{[^}]*picture_(\d+)\.jpg', text.replace('": ', '":'
            ).replace(', "', ',"'))}


def build(run: Path) -> dict:
    info = json.loads((run / "run.json").read_text())
    records = sorted((run / "record").glob("*/result.json"))
    record = records[0].parent if records else next(iter(sorted((run / "record").glob("*"))), run / "record" / "none")
    result = json.loads((record / "result.json").read_text()) if records else {}
    events, cells = lines(record / "events.jsonl"), lines(record / "cells.jsonl")
    messages = messages_of(record, events)
    opened = agy_opened(run)

    answers = {m["tool_call_id"]: plain(m["content"]) for m in messages if m["role"] == "tool"}
    system = next((plain(m["content"]) for m in messages if m["role"] == "system"), None)
    card = next((m for m in messages if m["role"] == "user"), None)
    asked, shown, extra_users = [], [], []  # per reply: its message; its pictures; other user messages
    for message in messages:
        if message["role"] == "assistant":
            asked.append(message)
            shown.append([])
            extra_users.append([])
        elif message["role"] == "user" and message is not card and asked:
            pics = pictures_of(message["content"])
            if pics:
                shown[-1] += pics
            else:
                extra_users[-1].append(plain(message["content"]))

    turns, other, current = [], [], None
    for event in events:
        kind = event.get("kind")
        if kind == "reply":
            i = event["turn"] - 1
            message = asked[i] if i < len(asked) else {}
            calls = [{"name": c["function"]["name"], "arguments": c["function"]["arguments"],
                      "answer": answers.get(c["id"])} for c in message.get("tool_calls") or []]
            current = {"turn": event["turn"], "t": event["t"], "seconds": event["seconds"],
                       "thinking": event.get("reasoning"), "text": event.get("text") or "", "calls": calls,
                       "cells": [c for c in cells if c.get("turn") == event["turn"]],
                       "pictures": shown[i] if i < len(shown) else [],
                       "messages_after": extra_users[i] if i < len(extra_users) else [],
                       "usage": event.get("usage") or {}, "finish_reason": event.get("finish_reason"),
                       "model_steps": [], "events": []}
            current["model_steps"] = pending_steps(other)
            turns.append(current)
        elif current is None or kind in STEPS:
            other.append(event)
        else:
            current["events"].append(event)
    fill_from_transcript(run, turns)
    closing = after_the_end(run, turns)
    start = pictures_of(card["content"]) if card else []
    if opened is not None:
        for picture in start + [p for t in turns for p in t["pictures"]]:
            picture["opened"] = picture["number"] in opened

    missing = []
    silent = [t["turn"] for t in turns if not t["thinking"]]
    if silent:
        missing.append(f"thinking: none came with replies {silent}")
    if any(not t["usage"] for t in turns):
        missing.append("usage: replies without token counts")
    if not records:
        missing.append("result.json: the episode did not end")
    unopened = [p["number"] for p in start + [p for t in turns for p in t["pictures"]] if p.get("opened") is False]
    if unopened:
        missing.append(f"pictures the model did not open: {unopened}")
    how = [p for p in (run / "agy_1_prompt.md", run / "before_system.md") if p.exists()]
    return {"format": FORMAT, "run": {k: v for k, v in info.items() if k != "pid"} | {"name": run.name},
            "result": result, "thinking_is": "the provider's summary of the model's thinking",
            "system": system, "before_system": how[0].read_text().split("\n=== MANUAL ===", 1)[0] if how else None,
            "card": plain(card["content"]) if card else None, "start_pictures": start, "turns": turns,
            "closing": closing, "other_events": other, "states": lines(record / "states.jsonl"),
            "record": str(record.relative_to(run)), "missing": missing}


def pending_steps(other: list[dict]) -> list[dict]:
    """Take the adapter's raw steps of the reply that was just read out of the unplaced events."""
    raw = [e for e in other if e.get("kind") in STEPS]
    other[:] = [e for e in other if e not in raw]
    return raw


def fill_from_transcript(run: Path, turns: list[dict]) -> None:
    """Replies whose steps the adapter did not log (late, or a run from before it did): read agy's transcript."""
    from gateway_agy import joined, sends, steps_after

    for brain in sorted((run / "agy_state" / "brain").glob("*")):
        steps = steps_after(run, brain.name, -1)
        logged = {s["step_index"] for t in turns for e in t["model_steps"] for s in e.get("steps") or []}
        last = -1
        for turn in turns:
            known = [s["step_index"] for e in turn["model_steps"] for s in e.get("steps") or []]
            if known:
                last = max(known)
                continue
            code = next((json.loads(c["arguments"]).get("code") for c in turn["calls"] if c["name"] == "python"), None)
            sent = next((s["step_index"] for s in steps if s["step_index"] > last and code and sends(s, code)), None)
            if sent is None:
                continue
            mine = [s for s in steps if last < s["step_index"] <= sent and s["step_index"] not in logged]
            said, last = joined(mine), sent
            turn["thinking"], turn["text"] = turn["thinking"] or said["reasoning"], turn["text"] or said["text"]
            turn["model_steps"].append({"kind": "agy_steps", "steps": mine, "from": "transcript"})
            turn["usage"] = turn["usage"] or {
                "prompt": sum((s.get("input_tokens") or 0) + (s.get("cache_read_tokens") or 0) for s in mine),
                "completion": sum(s.get("output_tokens") or 0 for s in mine),
                "cached": sum(s.get("cache_read_tokens") or 0 for s in mine)}


def after_the_end(run: Path, turns: list[dict]) -> dict | None:
    """What the session wrote after its last command (the episode was over)."""
    if (run / "closing.json").exists():
        return json.loads((run / "closing.json").read_text())
    from gateway_agy import joined, steps_after

    done = {s["step_index"] for t in turns for e in t["model_steps"] for s in e.get("steps") or []}
    if not done:
        return None
    for brain in sorted((run / "agy_state" / "brain").glob("*")):
        steps = steps_after(run, brain.name, max(done))
        said = joined(steps)
        if said["text"] or said["reasoning"]:
            return {"text": said["text"], "thinking": said["reasoning"], "steps": steps}
    return None


def fence(text: str, kind: str = "") -> str:
    return f"```{kind}\n{text.rstrip()}\n```"


def as_text(trace: dict) -> str:
    run, result = trace["run"], trace["result"]
    ended = "SUCCESS" if result.get("success") else "FAILURE"
    out = [f"# {run['task']} (seed {run['seed']}): {ended}", "",
           f"Instruction: {result.get('instruction', '')}",
           f"Ended: {result.get('end')} after {result.get('step')} of {result.get('step_limit')} steps, "
           f"{result.get('turns')} replies."]
    for turn in trace["turns"]:
        out += ["", f"## Reply {turn['turn']}"]
        if turn["thinking"]:
            out += ["", "Thinking:", turn["thinking"].strip()]
        if turn["text"].strip():
            out += ["", "Text:", turn["text"].strip()]
        for call in turn["calls"]:
            try:
                arguments = json.loads(call["arguments"])
            except ValueError:
                arguments = {"code": call["arguments"]}
            code = arguments.get("code")
            out += ["", f"{call['name']}:", fence(code, "python") if isinstance(code, str) else fence(call["arguments"])]
            if call["answer"]:
                out += ["", "Result:", fence(call["answer"])]
        if turn["pictures"]:
            out += ["", "Pictures seen: " + "; ".join(p["caption"] or f"picture {p['number']}" for p in turn["pictures"])]
        for text in turn["messages_after"]:
            out += ["", "Message to the model:", text]
    if trace["closing"]:
        out += ["", "## After the episode"]
        out += [part for part in ("", trace["closing"]["thinking"], trace["closing"]["text"]) if part is not None]
    return "\n".join(out).rstrip() + "\n"


def main() -> None:
    run = Path(sys.argv[1]).resolve()
    trace = build(run)
    (run / "trace.json").write_text(json.dumps(trace, ensure_ascii=False, indent=1) + "\n")
    (run / "trace.md").write_text(as_text(trace))
    print(f"{run.name}: {len(trace['turns'])} replies, {sum(bool(t['thinking']) for t in trace['turns'])} with thinking, "
          f"{len(as_text(trace)):,} characters of text; missing: {trace['missing'] or 'nothing'}")


if __name__ == "__main__":
    main()
