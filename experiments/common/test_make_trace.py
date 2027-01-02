"""Offline trace reconstruction from HexaShell records."""

import json

import make_trace


def test_repeated_reply_and_nudge_do_not_move_the_finish_call(tmp_path):
    record = tmp_path / "record" / "episode"
    record.mkdir(parents=True)
    (tmp_path / "run.json").write_text(json.dumps({"task": "test", "seed": 0}))
    reply = {"role": "assistant", "content": "One moment."}
    nudge = {"role": "user", "content": "Call a tool."}
    finish = {"id": "end", "function": {"name": "finish", "arguments": "{}"}}
    messages = [{"role": "user", "content": "Task"}, reply, nudge, reply, nudge,
                {"role": "assistant", "content": "Done.", "tool_calls": [finish]},
                {"role": "tool", "tool_call_id": "end", "content": "Finishing"}]
    (record / "transcript.json").write_text(json.dumps(messages))
    events = [{"kind": "reply", "turn": i, "t": i, "seconds": 1} for i in range(1, 4)]
    (record / "events.jsonl").write_text("\n".join(map(json.dumps, events)))

    trace = make_trace.build(tmp_path)
    first, second, last = trace["turns"]
    assert first["calls"] == second["calls"] == []
    assert first["messages_after"] == second["messages_after"] == [nudge["content"]]
    assert last["calls"] == [{"name": "finish", "arguments": "{}", "answer": "Finishing"}]
    assert "finish:" in make_trace.as_text(trace).split("## Reply 3")[1]


def test_fallback_keeps_the_old_reply_once_and_an_identical_new_reply(tmp_path):
    card = {"role": "user", "content": "Task"}
    reply = {"role": "assistant", "content": "Waiting.", "_blocks": []}
    before = [card, {"role": "assistant", "content": "First."}, reply | {"_blocks": [{"type": "thinking"}]}]
    notice = {"role": "user", "content": "Earlier replies omitted."}
    nudge = {"role": "user", "content": "Call a tool."}
    before.append(nudge)
    after = [card, notice, reply, nudge, reply, nudge]
    event = {"kind": "compaction", "number": 1, "mode": "fallback", "messages": [len(before), 4]}
    (tmp_path / "events.jsonl").write_text(json.dumps(event))
    (tmp_path / "transcript_before_compaction_1.json").write_text(json.dumps(before))
    (tmp_path / "transcript.json").write_text(json.dumps({"messages": after}))
    assert make_trace.messages_of(tmp_path) == [*before, notice, reply, nudge]
