#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["tiktoken==0.12.0"]
# ///
"""First level of the summary: one card per chosen trace of a pool (see select_pool.py).

    experiments/common/make_cards.py experiments/E01_.../pool [--only RUN ...] [--jobs 4]

A model reads one trace.md and fills in a fixed form: the scene, the key to the success, and the steps that led to it,
each with the state before, the code, the state after and the reason. Every card is checked against its trace: a code
line must stand in the trace's code, and a step count must be one the trace shows. A card that fails is asked for again,
with what was wrong, up to three times. Writes pool/cards/<run>.json and <run>.md; an existing card is kept.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import threading

import tiktoken

ROOT = Path(__file__).resolve().parents[2]
MODEL, EFFORT, TRIES = "claude-opus-5-6", "medium", 3
LIMIT, full = 0.85, threading.Event()  # the plan is shared with the user's own work
SYSTEM = ("You turn records of robot episodes into short cards that another robot agent will use in other kitchens. "
          "Write in English. State only what the record shows. Answer in the given JSON form.")
ASK = """Below is the record of one robot episode that ended in success: the model's thinking, its code, the results, and its
closing report. The benchmark ends an episode at the very step at which its success condition becomes true.

Fill in a card about how the task was done.

- scene: what the kitchen looked like as far as it mattered for the way it was done. One or two sentences.
- key: what made it succeed, in one or two sentences. Find it in the code and the results, above all in what was moving
  when the episode ended. The closing report and the thinking can be wrong: do not repeat a reason that the results do
  not bear out.
- steps: only the steps that led to the success, in order, usually three to six. Leave out looking, measuring, dry runs
  and attempts that led nowhere. For each step:
  - what: what is done, one short sentence.
  - before: the state it starts from: where the hand, the base and the object are, and what the numbers in the code mean
    (for example "x, y, z: the measured button; P: 2 cm beside the lever"). Another kitchen has other numbers, so a
    reader must be able to tell how each number follows from the scene.
  - code: the lines that did it, copied from the record's code exactly as they stand there, without prints, pictures and
    dry runs where these are lines of their own. At most five lines.
  - after: the state it led to, from the results.
  - step_after: the episode's step count when it was done, from the results (the limit minus "steps left").
  - why: only if the record shows a reason for doing it this way and not another, for example an attempt that failed
    before. Otherwise an empty string.

Be brief: every word costs the reader. Do not name the model, the seed or the record.
{again}
<record>
{record}
</record>"""
STEP = {"type": "object", "additionalProperties": False,
        "required": ["what", "before", "code", "after", "step_after", "why"],
        "properties": {"what": {"type": "string"}, "before": {"type": "string"},
                       "code": {"type": "array", "items": {"type": "string"}, "minItems": 1, "maxItems": 5},
                       "after": {"type": "string"}, "step_after": {"type": "integer"}, "why": {"type": "string"}}}
FORM = {"type": "object", "additionalProperties": False, "required": ["scene", "key", "steps"],
        "properties": {"scene": {"type": "string"}, "key": {"type": "string"},
                       "steps": {"type": "array", "items": STEP, "minItems": 1, "maxItems": 8}}}


def ask(prompt: str) -> dict:
    """One answer of ``claude -p`` in the form, and what it cost. Raises ValueError when there is none."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
    with tempfile.TemporaryDirectory() as empty:
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--effort", EFFORT, "--tools", "", "--setting-sources", "",
             "--strict-mcp-config", "--no-session-persistence", "--system-prompt", SYSTEM, "--output-format",
             "stream-json", "--verbose", "--json-schema", json.dumps(FORM)],
            input=prompt, capture_output=True, text=True, cwd=empty, env=env, timeout=900)
    try:
        lines = [json.loads(line) for line in done.stdout.splitlines() if line.strip()]
        for line in lines:
            window = (line.get("rate_limit_info", {}).get("unifiedWindows") or {}).get("five_hour", {})
            if window.get("utilization", 0) >= LIMIT:
                full.set()
        reply = next(line for line in lines if line.get("type") == "result")
        return {"card": reply["structured_output"], "usage": reply.get("usage"), "usd": reply.get("total_cost_usd")}
    except (ValueError, KeyError, StopIteration) as exc:
        raise ValueError((done.stdout or done.stderr)[-300:]) from exc


def wrong(card: dict, record: str) -> list[str]:
    """What the card says that its trace does not."""
    bare = lambda text: re.sub(r"\s+", "", text)  # noqa: E731
    code = bare("\n".join(re.findall(r"```python\n(.*?)```", record, re.S)))
    limit = int(re.search(r"after \d+ of (\d+) steps", record)[1])
    counts = {int(n) for n in re.findall(r"\bstep (\d+) of", record)}
    counts |= {limit - int(n) for n in re.findall(r"\[(\d+) steps left\]", record)}
    counts.add(int(re.search(r"after (\d+) of \d+ steps", record)[1]))
    out = []
    for number, step in enumerate(card["steps"], 1):
        for line in "\n".join(step["code"]).splitlines():
            if bare(line) and bare(line) not in code:
                out.append(f"step {number}: this code line is not in the record: {line.strip()}")
        if step["step_after"] not in counts:
            out.append(f"step {number}: the record shows no step count {step['step_after']}")
    return out


def markdown(item: dict, card: dict) -> str:
    out = [f"### {item['task']} ({item['steps']} steps)", f"Scene: {card['scene']}", f"Key: {card['key']}"]
    for number, step in enumerate(card["steps"], 1):
        out += [f"{number}. {step['what']}", f"   before: {step['before']}", "   code:"]
        out += [f"       {line}" for line in "\n".join(step["code"]).splitlines()]
        out.append(f"   after: {step['after']} (step {step['step_after']})")
        if step["why"].strip():
            out.append(f"   why: {step['why']}")
    return "\n".join(out) + "\n"


def make(pool: Path, item: dict) -> str:
    target = pool / "cards" / f"{item['run']}.json"
    if target.exists():
        return "kept"
    record = (ROOT / "runs" / pool.parent.name / item["experiment"] / item["run"] / "trace.md").read_text()
    again, spent, faults = "", 0.0, []
    for attempt in range(1, TRIES + 1):
        if full.is_set():
            return "FAILED: not started, the 5-hour limit is nearly used up"
        try:
            reply = ask(ASK.format(record=record, again=again))
        except ValueError as exc:
            return f"FAILED: {exc}"
        spent += reply["usd"] or 0
        faults = wrong(reply["card"], record)
        if not faults:
            break
        again = "\nAn earlier card for this record was wrong here; avoid it:\n- " + "\n- ".join(faults) + "\n"
    else:
        return f"FAILED: still wrong after {TRIES} tries: {faults}"
    text = markdown(item, reply["card"])
    tokens = len(tiktoken.get_encoding("o200k_base").encode(text))
    target.parent.mkdir(exist_ok=True)
    target.with_suffix(".md").write_text(text)
    target.write_text(json.dumps({"run": item["run"], "task": item["task"], "seed": item["seed"], "model": MODEL,
                                  "effort": EFFORT, "tries": attempt, "tokens": tokens, "list_price_usd": spent,
                                  "trace_sha256": hashlib.sha256(record.encode()).hexdigest(), "card": reply["card"]},
                                 indent=1, ensure_ascii=False) + "\n")
    return f"{tokens} tokens, {attempt} tries, ${spent:.2f}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pool", type=Path)
    ap.add_argument("--only", nargs="*", help="runs, chosen or not")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    pool = args.pool.resolve()
    if args.only:
        from select_pool import candidates
        items = [i for i in candidates(pool) if i["run"] in args.only]
    else:
        items = [i for i in csv.DictReader((pool / "pool.csv").open()) if i["chosen"] == "True"]
    failed = 0
    with ThreadPoolExecutor(args.jobs) as threads:
        for item, said in zip(items, threads.map(lambda i: make(pool, i), items)):
            print(f"{item['run']}: {said}", flush=True)
            failed += said.startswith("FAILED")
    print(f"{len(items)} cards, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
