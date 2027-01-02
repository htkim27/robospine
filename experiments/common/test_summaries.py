"""Tests of the parts of make_cards.py, compare_cards.py, retrieve_notes.py and compress_cards.py that ask no model.

    cd experiments/common && uv run --with pytest --with tiktoken --with pyyaml --with numpy pytest -q test_summaries.py
"""

import json

import compare_cards as D
import compress_cards as C
import make_cards as M
import retrieve_notes as R

RECORD = """# T (seed 0): SUCCESS

Ended: episode_over after 50 of 600 steps, 2 replies.

```python
print(robot.goto((0.1, 0.2, 1.0), speed=0.1))
```
Move: at (0.1, 0.2, 1.0)  20 steps  [580 steps left]
"""


def card(task="A", code="robot.home()", words=5):
    return {"title": task, "tasks": [task], "scene": "s", "key": "k " * words,
            "steps": [{"what": "w", "before": "b", "code": [code], "after": "a", "why": ""}]}


def test_a_card_is_checked_against_its_trace():
    step = {"code": ["print(robot.goto((0.1,0.2,1.0), speed=0.1))"], "step_after": 20}
    assert M.wrong({"steps": [step]}, RECORD) == []
    assert M.wrong({"steps": [step | {"step_after": 50}]}, RECORD) == []
    assert "not in the record" in M.wrong({"steps": [step | {"code": ["robot.goto((0.3, 0, 1))"]}]}, RECORD)[0]
    assert "no step count 33" in M.wrong({"steps": [step | {"step_after": 33}]}, RECORD)[0]


def test_chunks_keep_a_task_together_and_lose_nothing():
    cards = [card(t, words=60) for t in "AAABBBCC"]
    one = C.size(C.joined(cards[:3]))
    chunks = C.chunks_of(cards, one + 5)
    assert [c["title"] for chunk in chunks for c in chunk] == list("AAABBBCC")
    assert [{c["title"] for c in chunk} for chunk in chunks] == [{"A"}, {"B"}, {"C"}]
    assert len(C.chunks_of(cards, 10**6)) == 1
    assert [len(c) for c in C.chunks_of(cards[:3], one - 5)] == [2, 1]  # longer than a chunk by itself


def test_a_merged_card_is_checked_against_its_cards():
    source = [card("A", "robot.home()"), card("B", "robot.drive(1, 0, 0)")]
    assert C.faults_of(source, source, 10**6) == []
    assert "not in the cards" in C.faults_of([card("A", "robot.drive(2, 0, 0)"), source[1]], source, 10**6)[0]
    assert "must name exactly" in C.faults_of(source[:1], source, 10**6)[0]
    assert "tokens" in C.faults_of(source, source, 5)[0]


def test_rounds_end_within_the_budget(tmp_path, monkeypatch):
    def half(system, prompt, form):
        shown = json.loads(asked.pop(0))
        keep = [c | {"key": c["key"][: len(c["key"]) // 2]} for c in shown]
        return {"answer": {"cards": keep}, "usd": 0.0}
    asked: list = []
    monkeypatch.setattr(C, "ask", half)
    chunk = [card("A", words=400)]
    asked.append(json.dumps(chunk))
    out = C.shorten(chunk, 300, tmp_path / "1.json")
    assert C.size(C.joined(out)) < 300
    assert C.shorten(chunk, 300, tmp_path / "1.json") == out  # kept: nothing is asked again


class Pool:
    items = [{"task": t, "seed": s, "steps": str(n), "text": "x " * k} for t, s, n, k in
             (("A", 0, 90, 50), ("A", 1, 30, 50), ("B", 0, 10, 50), ("C", 0, 5, 5000))]
    count = staticmethod(lambda text: len(text.split()))


def test_actions_take_turns_and_the_budget_holds():
    found = {"actions": [{"tasks": ["A"]}, {"tasks": ["C", "B"]}, {"tasks": []}]}
    base = Pool.count(R.INTRO)
    taken = R.fill(Pool, found, base + 170)
    assert [(i["task"], i["seed"]) for i in taken] == [("A", 1), ("B", 0), ("A", 0)]  # C does not fit
    assert Pool.count(R.render(taken)) <= base + 170
    assert R.fill(Pool, {"actions": [{"tasks": []}]}, 10**6) == []


def test_every_action_gets_a_trace_before_one_gets_two():
    found = {"actions": [{"tasks": ["A"]}, {"tasks": ["A"]}, {"tasks": ["B"]}]}
    taken = R.fill(Pool, found, Pool.count(R.INTRO) + 115)
    assert [(i["task"], i["seed"]) for i in taken] == [("A", 1), ("B", 0)]
    taken = R.fill(Pool, found, 10**6)
    assert [(i["task"], i["seed"]) for i in taken] == [("A", 1), ("B", 0), ("A", 0)]


def test_bm25_prefers_the_rarer_shared_word():
    texts = ["Open the drawer.", "Open the cabinet door.", "Close the fridge door."]
    scores = R.bm25("Open the drawer.", texts)
    assert scores.index(max(scores)) == 0


def test_a_comparison_must_quote_every_failed_record():
    one = {"did": "d", "quote": "print(robot.goto((0.1, 0.2, 1.0), speed=0.1))"}
    assert D.wrong({"failed": [one]}, [RECORD]) == []
    assert "not in it" in D.wrong({"failed": [one | {"quote": "robot.goto((9, 9, 9))"}]}, [RECORD])[0]
    assert "2 entries" in D.wrong({"failed": [one]}, [RECORD, RECORD])[0]


def test_the_contrast_changes_only_its_two_parts(tmp_path):
    (tmp_path / "cards").mkdir(), (tmp_path / "contrast").mkdir()
    (tmp_path / "pool.csv").write_text("task,run,chosen\nA,r1,True\nA,r2,True\nA,r3,False\n")
    body = {k: v for k, v in card("A").items() if k not in ("title", "tasks")}
    for run in ("r1", "r2"):
        (tmp_path / "cards" / f"{run}.json").write_text(json.dumps({"card": body}))
    (tmp_path / "contrast" / "r1.json").write_text(json.dumps({"decided": "far", "evidence": "20 cm", "sure": False}))
    plain, both = C.first_cards(tmp_path), C.first_cards(tmp_path, contrast=True)
    text = C.markdown(both[0])
    assert "Decided: far (Not certain.)\nEvidence: 20 cm\n" in text
    assert text.replace("Decided: far (Not certain.)\nEvidence: 20 cm\n", "") == C.markdown(plain[0])
    assert C.markdown(both[1]) == C.markdown(plain[1])  # no failed run in its scene
