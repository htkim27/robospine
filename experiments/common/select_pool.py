#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["tiktoken==0.12.0"]
# ///
"""Choose one successful trace per scene (task and seed) as the experience of a study.

    experiments/common/select_pool.py experiments/E01_.../pool judge [--only RUN ...] [--jobs 4]
    experiments/common/select_pool.py experiments/E01_.../pool choose

``judge`` lets a model read the successful traces of the experiments named in pool/experiments.txt, one at a time and
without the name of the model that made it, and writes pool/judged/<run>.json (kept: a judged trace is not judged
again). Of each scene it reads the trace with the fewest steps first and goes on only while none has passed: a longer
one could not be chosen any more. It stops when the plan's 5-hour limit is used to 85%. ``choose`` applies the order of pool/README.md and writes pool.csv (every candidate and why) and the bundle
pool.tar.gz (trace.json and trace.md of the chosen runs, the same bytes every time).
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import threading

import tiktoken

ROOT = Path(__file__).resolve().parents[2]
MODEL, EFFORT = "claude-opus-5-6", "medium"
SYSTEM = "You check records of robot episodes. Judge only from what the record shows. Answer in the given JSON form."
ASK = """Below is the record of one robot episode that ended in success. The benchmark ends an episode at the very step at
which its success condition becomes true, so the last motion before "EpisodeOver" is what completed the task (its result
is cut off, because the episode was over).

Answer these questions about the record:

1. last_motion: what the hand or the base was doing when the episode ended, in one sentence, from the code of the last
   reply and the results before it. If the last reply holds several motions, use the step counts to tell which one it was.
2. intended: true if the task was completed by motions made on purpose to do it (a retreat after a deliberate press or
   release counts as on purpose). false if the record shows that it was completed by accident: by an unplanned contact, or
   while the model was doing something else and did not know that the task was being done.
3. explanation: "wrong" if the closing report ("After the episode") names a motion or a reason as what achieved the
   task, and the record contradicts it. "right" if it names one and the record agrees. "none" if it names none. A report
   that is short, or that is unsure whether the episode succeeded, is not wrong for that.
4. evidence: the lines or numbers of the record that your answers to 2 and 3 rest on, short.
5. sure: false if a careful reader could answer 2 or 3 differently.

<record>
{record}
</record>"""
LIMIT, full = 0.85, threading.Event()  # the plan is shared with the user's own work
FORM = {"type": "object", "additionalProperties": False,
        "required": ["last_motion", "intended", "explanation", "evidence", "sure"],
        "properties": {"last_motion": {"type": "string"}, "intended": {"type": "boolean"},
                       "explanation": {"enum": ["right", "none", "wrong"]}, "evidence": {"type": "string"},
                       "sure": {"type": "boolean"}}}


def candidates(pool: Path) -> list[dict]:
    """The successful counted runs of the experiments the pool draws from."""
    out = []
    for name in (pool / "experiments.txt").read_text().split():
        seen = set()
        for row in csv.DictReader((pool.parent / name / "results.csv").open()):
            key = (row["condition"], row["task"], row["seed"])
            if row["status"] != "ok" or row["draft"] == "True" or key in seen:
                continue
            seen.add(key)
            if row["success"] == "True":
                out.append({k: row[k] for k in ("run", "condition", "task", "model")}
                           | {"experiment": name, "seed": int(row["seed"]), "steps": int(row["step"])})
    return out


def folder(pool: Path, item: dict) -> Path:
    return ROOT / "runs" / pool.parent.name / item["experiment"] / item["run"]


def judge(pool: Path, item: dict) -> str:
    target = pool / "judged" / f"{item['run']}.json"
    if target.exists():
        return "kept"
    if full.is_set():
        return "FAILED: not started, the 5-hour limit is nearly used up"
    record = (folder(pool, item) / "trace.md").read_text()
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
    with tempfile.TemporaryDirectory() as empty:
        done = subprocess.run(
            ["claude", "-p", "--model", MODEL, "--effort", EFFORT, "--tools", "", "--setting-sources", "",
             "--strict-mcp-config", "--no-session-persistence", "--system-prompt", SYSTEM, "--output-format",
             "stream-json", "--verbose", "--json-schema", json.dumps(FORM)],
            input=ASK.format(record=record), capture_output=True, text=True, cwd=empty, env=env, timeout=600)
    try:
        lines = [json.loads(line) for line in done.stdout.splitlines() if line.strip()]
        for line in lines:
            window = (line.get("rate_limit_info", {}).get("unifiedWindows") or {}).get("five_hour", {})
            if window.get("utilization", 0) >= LIMIT:
                full.set()
        reply = next(line for line in lines if line.get("type") == "result")
        answer = reply["structured_output"]
        assert set(answer) == set(FORM["required"])
    except (ValueError, KeyError, AssertionError, TypeError, StopIteration):
        return f"FAILED: {(done.stdout or done.stderr)[-300:]}"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps({"run": item["run"], "model": MODEL, "effort": EFFORT,
                                  "trace_sha256": hashlib.sha256(record.encode()).hexdigest(), **answer,
                                  "usage": reply.get("usage"), "list_price_usd": reply.get("total_cost_usd")},
                                 indent=1, ensure_ascii=False) + "\n")
    return f"intended={answer['intended']} explanation={answer['explanation']} sure={answer['sure']}"


def passes(item: dict) -> bool:
    return item["intended"] and item["explanation"] != "wrong"


def judge_scene(pool: Path, items: list[dict]) -> list[str]:
    said = []
    for item in sorted(items, key=lambda i: (i["steps"], i["run"])):
        said.append(f"{item['run']}: {judge(pool, item)}")
        path = pool / "judged" / f"{item['run']}.json"
        if not path.exists() or passes(json.loads(path.read_text())):
            break
    return said


def by_scene(items: list[dict]) -> dict:
    out: dict = {}
    for item in items:
        out.setdefault((item["task"], item["seed"]), []).append(item)
    return dict(sorted(out.items()))


def rank(item: dict) -> tuple:
    """The order of pool/README.md: on purpose, not explained wrongly, fewer steps. One that was not judged has more
    steps than one that passed."""
    return (item["intended"] == "", not item["intended"], item["explanation"] == "wrong", item["steps"], item["run"])


def choose(pool: Path) -> None:
    items = candidates(pool)
    corrections = pool / "corrections.json"  # judgments changed by hand, each with its reason
    fixed = json.loads(corrections.read_text()) if corrections.exists() else {}
    enc = tiktoken.get_encoding("o200k_base")
    for item in items:
        path = pool / "judged" / f"{item['run']}.json"
        found = json.loads(path.read_text()) if path.exists() else dict.fromkeys(("intended", "explanation", "sure"), "")
        item |= {k: found[k] for k in ("intended", "explanation", "sure")} | {"corrected": ""}
        if item["run"] in fixed:
            item |= fixed[item["run"]]["set"] | {"corrected": fixed[item["run"]]["why"]}
        item["md_tokens"] = len(enc.encode((folder(pool, item) / "trace.md").read_text(), disallowed_special=()))
    scenes = by_scene(items)
    for key, group in scenes.items():
        judged = [i for i in group if i["intended"] != ""]
        skipped = [i for i in group if i["intended"] == ""]
        if not judged or any(i["steps"] < min((g["steps"] for g in judged if passes(g)), default=10**9) for i in skipped):
            sys.exit(f"{key}: not judged far enough, run `judge` again")
    chosen = []
    for key in scenes:
        scenes[key].sort(key=rank)
        for place, item in enumerate(scenes[key]):
            item["chosen"] = place == 0
        chosen.append(scenes[key][0])
    fields = ["task", "seed", "chosen", "experiment", "run", "condition", "model", "steps", "md_tokens", "intended",
              "explanation", "sure", "corrected"]
    with (pool / "pool.csv").open("w", newline="") as out:
        table = csv.DictWriter(out, fields, extrasaction="ignore", lineterminator="\n")
        table.writeheader()
        table.writerows(item for group in scenes.values() for item in group)
    blob = io.BytesIO()
    with tarfile.open(fileobj=blob, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for item in chosen:
            for name in ("trace.json", "trace.md"):
                data = (folder(pool, item) / name).read_bytes()
                info = tarfile.TarInfo(f"{item['run']}/{name}")
                info.size, info.mode = len(data), 0o644
                tar.addfile(info, io.BytesIO(data))
    packed = gzip.compress(blob.getvalue(), mtime=0)
    (pool / "pool.tar.gz").write_bytes(packed)
    print(f"{len(items)} candidates, {len(chosen)} scenes, {sum(i['md_tokens'] for i in chosen):,} tokens, "
          f"sha256 {hashlib.sha256(packed).hexdigest()}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pool", type=Path)
    ap.add_argument("step", choices=["judge", "choose"])
    ap.add_argument("--only", nargs="*", help="runs to judge")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    pool = args.pool.resolve()
    if args.step == "choose":
        return choose(pool)
    if args.only:
        scenes = [[i] for i in candidates(pool) if i["run"] in args.only]
    else:
        scenes = list(by_scene(candidates(pool)).values())
    failed = 0
    with ThreadPoolExecutor(args.jobs) as threads:
        for said in threads.map(lambda group: judge_scene(pool, group), scenes):
            print("\n".join(said), flush=True)
            failed += "FAILED" in said[-1]
    print(f"{len(scenes)} scenes, {failed} not finished")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
