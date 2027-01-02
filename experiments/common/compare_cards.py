#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["tiktoken==0.12.0"]
# ///
"""Second level of the contrast summary: what decided between success and failure in the same scene.

    experiments/common/compare_cards.py experiments/E01_.../pool [--only RUN ...] [--jobs 4]

For every chosen trace of a pool (see select_pool.py) whose scene also has failed runs in the experiments of
pool/experiments.txt, a model reads the successful trace, its card and all failed traces of the scene, and writes two
things more about it: "decided", what decided the outcome, and "evidence", what the runs did that shows it. For each
failed run it must quote a line of that run's record, and the quote is checked. Writes pool/contrast/<run>.json; an
existing one is kept. The cards themselves are not changed. compress_cards.py --contrast uses both.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

from ask_claude import EFFORT, MODEL, ask, form

ROOT = Path(__file__).resolve().parents[2]
TRIES = 3
SYSTEM = ("You compare records of robot episodes in the same scene and find out why one succeeded and the others did not. "
          "Write in English. State only what the records show. Answer in the given JSON form.")
ASK = """Below are records of robot episodes with the same task in the same kitchen, from the same start: one that ended in
success, with a card that sums it up, and {number} that failed. The benchmark ends an episode at the very step at which
its success condition becomes true; a failed one ran out of steps or was given up while the condition was not true. Some
records contain notes that the model was given about an earlier episode.

Another robot agent will read your answer in other kitchens, below the card. Fill in:

- failed: for each failed record, in their order:
  - did: what it did where it went another way than the success, and how it ended, one sentence.
  - quote: one line of that record, copied exactly, that shows it (a line of code or of a result).
- decided: what decided the outcome, in one or two sentences, as something the reader can act on: what to do, and what
  not to do or not to rely on. With the numbers where they decided (how far, which angle, which side). Find it in the
  code and the results: closing reports and thinking can be wrong. The records may differ in many ways; name only what
  the results show to have mattered. If they do not show what decided, say what differed and that it is not certain.
- evidence: what in the records shows it, one sentence, successes and failures side by side with their numbers.
- sure: false if a careful reader of these records could name another cause.

Be brief: every word costs the reader. Do not name models, seeds or records. Do not repeat the card.
{again}
<card>
{card}
</card>

<success>
{success}
</success>

{failures}"""
TEXT = {"type": "string"}


def failures(pool: Path) -> dict:
    """The failed counted runs of the pool's experiments by scene."""
    out: dict = {}
    for name in (pool / "experiments.txt").read_text().split():
        seen = set()
        for row in csv.DictReader((pool.parent / name / "results.csv").open()):
            key = (row["condition"], row["task"], row["seed"])
            if row["status"] != "ok" or row["draft"] == "True" or key in seen:
                continue
            seen.add(key)
            if row["success"] != "True":
                out.setdefault((row["task"], row["seed"]), []).append({"experiment": name, "run": row["run"]})
    return out


def wrong(answer: dict, records: list[str]) -> list[str]:
    bare = lambda text: re.sub(r"\s+", "", text)  # noqa: E731
    if len(answer["failed"]) != len(records):
        return [f"\"failed\" must have {len(records)} entries, one per failed record"]
    return [f"the quote for failed record {n} is not in it: {item['quote']}"
            for n, (item, record) in enumerate(zip(answer["failed"], records), 1)
            if len(bare(item["quote"])) < 8 or bare(item["quote"]) not in bare(record)]


def compare(pool: Path, item: dict, failed: list[dict]) -> str:
    target = pool / "contrast" / f"{item['run']}.json"
    if target.exists():
        return "kept"
    read = lambda i: (ROOT / "runs" / pool.parent.name / i["experiment"] / i["run"] / "trace.md").read_text()  # noqa: E731
    success, records = read(item), [read(i) for i in failed]
    shape = form(failed={"type": "array", "items": form(did=TEXT, quote=TEXT), "minItems": 1}, decided=TEXT,
                 evidence=TEXT, sure={"type": "boolean"})
    shown = "\n\n".join(f"<failure_{n}>\n{r}\n</failure_{n}>" for n, r in enumerate(records, 1))
    again, spent, faults = "", 0.0, []
    for attempt in range(1, TRIES + 1):
        try:
            reply = ask(SYSTEM, ASK.format(number=len(records), success=success, failures=shown, again=again,
                                           card=(pool / "cards" / f"{item['run']}.md").read_text()), shape)
        except ValueError as exc:
            return f"FAILED: {exc}"
        spent += reply["usd"] or 0
        faults = wrong(reply["answer"], records)
        if not faults:
            break
        again = "\nAn earlier answer was wrong here; avoid it:\n- " + "\n- ".join(faults) + "\n"
    else:
        return f"FAILED: still wrong after {TRIES} tries: {faults}"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps({"run": item["run"], "task": item["task"], "seed": item["seed"], "failed_runs": failed,
                                  "model": MODEL, "effort": EFFORT, "tries": attempt, "list_price_usd": spent,
                                  "sha256": [hashlib.sha256(r.encode()).hexdigest() for r in (success, *records)],
                                  **reply["answer"]}, indent=1, ensure_ascii=False) + "\n")
    return f"{len(records)} failed, {attempt} tries, sure={reply['answer']['sure']}, ${spent:.2f}"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pool", type=Path)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    pool = args.pool.resolve()
    lost = failures(pool)
    items = [i for i in csv.DictReader((pool / "pool.csv").open()) if i["chosen"] == "True"
             and (i["task"], i["seed"]) in lost and (not args.only or i["run"] in args.only)]
    bad = 0
    with ThreadPoolExecutor(args.jobs) as threads:
        said = threads.map(lambda i: compare(pool, i, lost[i["task"], i["seed"]]), items)
        for item, text in zip(items, said):
            print(f"{item['run']}: {text}", flush=True)
            bad += text.startswith("FAILED")
    print(f"{len(items)} scenes, {sum(len(lost[i['task'], i['seed']]) for i in items)} failed runs, {bad} not done")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
