#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["tiktoken==0.12.0", "fastembed==0.7.3", "numpy>=2"]
# ///
"""Condition B: for each scene, the raw traces of a pool that its instruction calls for, up to a token budget.

    experiments/common/retrieve_notes.py experiments/E01_.../pool experiments/E01_.../E01_05_main --out notes/raw
        [--instructions instructions] [--budget 16000] [--only TASK_sSEED ...]

Per instruction (scenes with the same one share the answer):
1. a model splits the instruction into the actions it takes, without seeing the pool;
2. per action, BM25 and embeddings each rank the pool by its instructions; their ranks are merged and the first 20 stay;
3. the model says which of those show the same action, the best first; it may say none;
4. the actions take turns: each adds its best task's trace with the fewest steps that is not in yet and still fits. In
   the first round an action passes if a trace of one of its tasks is in already, so that every action gets one first.

Writes <out>/<task>_s<seed>.md and <out>/<task>_s<seed>.json (what was asked, found and taken). Existing files are kept.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
import math
from pathlib import Path
import re
import sys
import tarfile

import tiktoken

from ask_claude import EFFORT, MODEL, ask, form

EMBEDDER, KEEP = "BAAI/bge-base-en-v1.5", 20
INTRO = ("These are complete records of earlier episodes, done with the same tools in other kitchens. All of them ended "
         "in success. Their tasks are not yours: each may show how to do one part of it. Layouts, appliances and all "
         "positions can differ. The section \"After the episode\" is what the acting model wrote at the end; nobody "
         "checked it, and it can be wrong about why the episode succeeded.")
SYSTEM = "You plan for a one-armed mobile robot in a kitchen. Answer in the given JSON form."
SPLIT = """The robot is given this instruction:

{instruction}

List the physical actions it takes, in order, each as a short instruction of its own in the style of "Open the drawer."
or "Pick the apple from the counter and place it in the bowl." Picking something up and putting it down is one action.
Include an action that the instruction does not say but that cannot be avoided, such as opening a door that is in the
way. Do not list looking or driving on the way, unless getting somewhere is itself what is asked."""
PICK = """A robot has to do this action, as one part of a longer task:

{action}

These are earlier tasks of which there are records:

{listed}

Which of them would show the robot how to do the action? Choose those that take the same movement on the same kind of
object or part, even if the names or places differ. The best first. Do not choose one that merely mentions the same
object. If none fits, answer with an empty list."""
TEXT = {"type": "string"}


def words(text: str) -> list[str]:
    return re.findall(r"[a-z]+", text.lower())


def bm25(query: str, texts: list[str], k1: float = 1.5, b: float = 0.75) -> list[float]:
    docs = [words(t) for t in texts]
    mean = sum(map(len, docs)) / len(docs)
    out = []
    for doc in docs:
        score = 0.0
        for word in set(words(query)):
            n, tf = sum(word in d for d in docs), doc.count(word)
            score += math.log(1 + (len(docs) - n + 0.5) / (n + 0.5)) * tf * (k1 + 1) / (
                tf + k1 * (1 - b + b * len(doc) / mean))
        out.append(score)
    return out


class Pool:
    def __init__(self, folder: Path):
        from fastembed import TextEmbedding
        self.items = [r for r in csv.DictReader((folder / "pool.csv").open()) if r["chosen"] == "True"]
        with tarfile.open(folder / "pool.tar.gz") as tar:
            for item in self.items:
                item["text"] = tar.extractfile(f"{item['run']}/trace.md").read().decode()
                item["instruction"] = re.search(r"^Instruction: (.+)$", item["text"], re.M)[1]
        encoding = tiktoken.get_encoding("o200k_base")
        self.count = lambda text: len(encoding.encode(text, disallowed_special=()))
        # one entry per wording: the kitchens of a task that share it are not listed five times
        self.wordings = sorted({(i["task"], i["instruction"]) for i in self.items})
        self.embed = TextEmbedding(EMBEDDER)
        self.vectors = list(self.embed.passage_embed([w for _, w in self.wordings]))

    def near(self, action: str) -> list[int]:
        """The wordings nearest to an action: both rankings merged by reciprocal rank."""
        vector = next(iter(self.embed.query_embed([action])))
        scores = [bm25(action, [w for _, w in self.wordings]), [float(vector @ v) for v in self.vectors]]
        merged = [0.0] * len(self.wordings)
        for one in scores:
            for rank, index in enumerate(sorted(range(len(one)), key=lambda i: -one[i])):
                merged[index] += 1 / (60 + rank)
        return sorted(range(len(merged)), key=lambda i: -merged[i])[:KEEP]


def look_up(pool: Pool, instruction: str) -> dict:
    split = ask(SYSTEM, SPLIT.format(instruction=instruction),
                form(actions={"type": "array", "items": TEXT, "minItems": 1, "maxItems": 10}))
    out = {"instruction": instruction, "actions": [], "usd": split["usd"] or 0}
    for action in split["answer"]["actions"]:
        near = pool.near(action)
        listed = "\n".join(f"{n}. {pool.wordings[i][1]}" for n, i in enumerate(near, 1))
        picked = ask(SYSTEM, PICK.format(action=action, listed=listed),
                     form(fitting={"type": "array", "items": {"type": "integer", "minimum": 1, "maximum": len(near)}}))
        tasks = list(dict.fromkeys(pool.wordings[near[n - 1]][0] for n in picked["answer"]["fitting"]))
        out["actions"].append({"action": action, "candidates": [pool.wordings[i][1] for i in near], "tasks": tasks})
        out["usd"] += picked["usd"] or 0
    return out


def render(items: list[dict]) -> str:
    return "\n\n".join([INTRO] + [f"<record number=\"{n}\">\n{i['text'].strip()}\n</record>"
                                  for n, i in enumerate(items, 1)]) + "\n"


def fill(pool: Pool, found: dict, budget: int) -> list[dict]:
    """The actions take turns until nothing more fits, first those that no trace shows yet. Within a task the trace with
    the fewest steps comes first."""
    queues = []
    for action in found["actions"]:
        queues.append([item for task in action["tasks"]
                       for item in sorted((i for i in pool.items if i["task"] == task), key=lambda i: int(i["steps"]))])
    taken: list[dict] = []
    first = moved = True
    while moved or first:
        covering, first, moved = first, False, False
        for action, queue in zip(found["actions"], queues):
            if covering and any(i["task"] in action["tasks"] for i in taken):
                continue
            while queue:
                item = queue.pop(0)
                if item not in taken and pool.count(render(taken + [item])) <= budget:
                    taken.append(item)
                    moved = True
                    break
    return taken


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pool", type=Path)
    ap.add_argument("experiment", type=Path)
    ap.add_argument("--out", required=True)
    ap.add_argument("--instructions", default="instructions")
    ap.add_argument("--budget", type=int, default=16000)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()
    out = args.experiment / args.out
    out.mkdir(parents=True, exist_ok=True)
    scenes = {p.stem: p.read_text().strip() for p in sorted((args.experiment / args.instructions).glob("*.txt"))
              if (not args.only or p.stem in args.only) and not (out / f"{p.stem}.md").exists()}
    if not scenes:
        return print("nothing to do")
    pool = Pool(args.pool)
    known = {}
    for path in out.glob("*.json"):
        old = json.loads(path.read_text())
        known[old["instruction"]] = old
    asked = [i for i in dict.fromkeys(scenes.values()) if i not in known]
    failed = 0
    with ThreadPoolExecutor(args.jobs) as threads:
        for instruction, job in [(i, threads.submit(look_up, pool, i)) for i in asked]:
            try:
                known[instruction] = job.result()
            except ValueError as exc:
                print(f"FAILED: {instruction}: {exc}")
                failed += 1
    for scene, instruction in scenes.items():
        if instruction not in known:
            continue
        taken = fill(pool, known[instruction], args.budget)
        text = render(taken) if taken else ""
        if not taken:
            print(f"{scene}: nothing fits")
            continue
        (out / f"{scene}.md").write_text(text)
        (out / f"{scene}.json").write_text(json.dumps(
            {k: known[instruction][k] for k in ("instruction", "actions", "usd")}
            | {"model": MODEL, "effort": EFFORT, "embedder": EMBEDDER, "budget": args.budget, "tokens": pool.count(text),
               "taken": [{k: i[k] for k in ("task", "seed", "run", "steps", "md_tokens")} for i in taken]},
            indent=1, ensure_ascii=False) + "\n")
        print(f"{scene}: {pool.count(text)} tokens: " + ", ".join(f"{i['task']} s{i['seed']}" for i in taken))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
