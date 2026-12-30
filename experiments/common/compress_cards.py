#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["tiktoken==0.12.0", "pyyaml==6.0.3"]
# ///
"""Condition C: all cards of a pool, joined and then merged and shortened again and again until they fit a budget.

    experiments/common/compress_cards.py experiments/E01_.../pool experiments/E01_.../E01_05_main --out notes/nexussum
        [--budget 16000] [--chunk 6000] [--jobs 4] [--take 2 3] [--contrast]

NexusSum (arXiv 2505.24575) for robot traces. Its first stages are make_cards.py: one card per trace. Here its compressor
runs in rounds. A round cuts the joined cards into chunks of up to --chunk tokens without splitting a task that fits
into one, and a model rewrites every chunk to about half its length, merging what several kitchens have in common. So the
first round mostly sees the kitchens of one task, and later rounds see several tasks at once. It ends with the first text
within the budget, after ten rounds at most. Every code line of a round must stand in the text it was made from.

Writes <out>/rounds/<round>/<chunk>.json (kept, so an interrupted run goes on), <out>/summary.md, and the same text as
<out>/<task>.md for every task of the experiment. With --take it stops after the last round named there, whatever its
size, and writes the text of each of these rounds to <out>/round<n>/ instead.

With --contrast the cards of scenes that also have failed runs carry two things more, from compare_cards.py: what decided
between success and failure, and what shows it. Everything else is the same.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

import tiktoken
import yaml

from ask_claude import EFFORT, MODEL, ask, form

ROUNDS, TRIES = 10, 3
encoding = tiktoken.get_encoding("o200k_base")
INTRO = ("This is a summary of earlier episodes, done with the same tools in other kitchens. All of them ended in "
         "success. Their tasks are not yours: a part of it may show how to do one part of yours. Layouts, appliances and "
         "all positions can differ. In each card, \"before\" says what the numbers of the code mean, so that you can put "
         "in your own.")
CONTRAST_INTRO = ("This is a summary of earlier episodes, done with the same tools in other kitchens. The steps are those of "
                  "episodes that ended in success. Where others failed in the same scene, \"Decided\" says what made the "
                  "difference and \"Evidence\" what shows it. Their tasks are not yours: a part of it may show how to do one "
                  "part of yours. Layouts, appliances and all positions can differ. In each card, \"before\" says what the "
                  "numbers of the code mean, so that you can put in your own.")
CONTRAST_ASK = """- decided, evidence: some cards say what decided between success and failure in the same kitchen, and what shows it. Keep
  this before anything else. Merge what is the same, say in how many kitchens it was seen, and keep apart what was not
  certain. Use empty strings if no card says it.
"""
SYSTEM = ("You merge short cards about robot episodes into fewer and shorter ones that another robot agent will use in "
          "other kitchens. Write in English. State only what the cards say. Answer in the given JSON form.")
ASK = """Below are cards about robot episodes that ended in success. Each tells how a task was done in one or more kitchens:
the scene, the key to the success, and the steps, each with the state before, the code, the state after and the reason.

Rewrite them as fewer, shorter cards with about {target} tokens in all (they have {size} now).

- Merge cards that did the same thing in the same way. Say in "scene" in what the kitchens differed as far as it changed
  what was done, and keep what held in all of them.
- Where kitchens needed different ways, keep each way and say what decides between them.
- Every task that has a card now must still be found in a title.
- Keep first what a reader cannot find out alone: what makes it succeed, distances, angles, directions and speeds that
  worked, and the reasons. Drop first what is obvious, positions that hold in one kitchen only, and what is said twice.
- code: copy lines from the cards exactly as they stand there. "before" must say what their numbers mean.
- why: an empty string if there is nothing to say.
{again}
<cards>
{cards}
</cards>"""
TEXT = {"type": "string"}
STEP = form(what=TEXT, before=TEXT, code={"type": "array", "items": TEXT, "maxItems": 5}, after=TEXT, why=TEXT)
CARD = form(title=TEXT, tasks={"type": "array", "items": TEXT, "minItems": 1}, scene=TEXT, key=TEXT,
            steps={"type": "array", "items": STEP, "minItems": 1, "maxItems": 8})
FORM = form(cards={"type": "array", "items": CARD, "minItems": 1})
CONTRAST_CARD = form(**{k: v for k, v in CARD["properties"].items() if k != "steps"}, decided=TEXT, evidence=TEXT,
                     steps=CARD["properties"]["steps"])
CONTRAST_FORM = form(cards={"type": "array", "items": CONTRAST_CARD, "minItems": 1})


def size(text: str) -> int:
    return len(encoding.encode(text, disallowed_special=()))


def markdown(card: dict) -> str:
    out = [f"### {card['title']}", f"Scene: {card['scene']}", f"Key: {card['key']}"]
    out += [f"{name.capitalize()}: {card[name]}" for name in ("decided", "evidence") if card.get(name, "").strip()]
    for number, step in enumerate(card["steps"], 1):
        out += [f"{number}. {step['what']}", f"   before: {step['before']}"]
        lines = [line for line in "\n".join(step["code"]).splitlines() if line.strip()]
        out += ["   code:"] + [f"       {line}" for line in lines] if lines else []
        out.append(f"   after: {step['after']}")
        out += [f"   why: {step['why']}"] if step["why"].strip() else []
    return "\n".join(out) + "\n"


def joined(cards: list[dict]) -> str:
    return "\n".join(markdown(c) for c in cards)


def first_cards(pool: Path, contrast: bool = False) -> list[dict]:
    out = []
    for item in csv.DictReader((pool / "pool.csv").open()):
        if item["chosen"] == "True":
            card = json.loads((pool / "cards" / f"{item['run']}.json").read_text())["card"]
            if contrast:
                path = pool / "contrast" / f"{item['run']}.json"
                found = json.loads(path.read_text()) if path.exists() else {"decided": "", "evidence": "", "sure": True}
                unsure = "" if found["sure"] else " (Not certain.)"
                card |= {"decided": found["decided"] + unsure, "evidence": found["evidence"]}
            out.append({"title": item["task"], "tasks": [item["task"]], **card})
    return out


def chunks_of(cards: list[dict], limit: int) -> list[list[dict]]:
    """Neighbours together up to the limit; a task is only cut when it is longer than the limit by itself."""
    groups: list[list[dict]] = []
    for card in cards:
        if groups and groups[-1][-1]["tasks"][0] == card["tasks"][0]:
            groups[-1].append(card)
        else:
            groups.append([card])
    out: list[list[dict]] = []
    for group in groups:
        if out and size(joined(out[-1] + group)) <= limit:
            out[-1] += group
        elif size(joined(group)) <= limit:
            out.append(list(group))
        else:
            for card in group:
                if out and out[-1][0]["tasks"][0] == group[0]["tasks"][0] and size(joined(out[-1] + [card])) <= limit:
                    out[-1].append(card)
                else:
                    out.append([card])
    return out


def faults_of(cards: list[dict], source: list[dict], target: int) -> list[str]:
    bare = lambda text: re.sub(r"\s+", "", text)  # noqa: E731
    code = bare("\n".join(line for c in source for s in c["steps"] for line in s["code"]))
    out = [f"this code line is not in the cards: {line.strip()}" for c in cards for s in c["steps"]
           for line in "\n".join(s["code"]).splitlines() if bare(line) not in code]
    had, has = {t for c in source for t in c["tasks"]}, {t for c in cards for t in c["tasks"]}
    if had != has:
        out.append(f"\"tasks\" must name exactly these, by these names: {sorted(had)}; they were {sorted(has)}")
    if size(joined(cards)) > 1.15 * target:
        out.append(f"it had {size(joined(cards))} tokens; at most {target} are wanted")
    return out


def shorten(chunk: list[dict], target: int, path: Path) -> list[dict]:
    text = joined(chunk)
    key = hashlib.sha256(f"{target}\n{text}".encode()).hexdigest()
    if path.exists() and (old := json.loads(path.read_text()))["source_sha256"] == key:
        return old["cards"]
    names = ", ".join(dict.fromkeys(t for c in chunk for t in c["tasks"]))
    contrast = "decided" in chunk[0]
    again, spent, best = (CONTRAST_ASK if contrast else "") + f"- tasks: the tasks a card covers, by these names: {names}.\n", 0.0, None
    for attempt in range(1, TRIES + 1):
        reply = ask(SYSTEM, ASK.format(target=target, size=size(text), cards=text, again=again),
                    CONTRAST_FORM if contrast else FORM)
        cards, spent = reply["answer"]["cards"], spent + (reply["usd"] or 0)
        faults = faults_of(cards, chunk, target)
        hard = [f for f in faults if "tokens" not in f]
        if not hard and (best is None or size(joined(cards)) < size(joined(best))):
            best = cards
        if not faults:
            break
        again += "\nAn earlier answer was wrong here; avoid it:\n- " + "\n- ".join(faults) + "\n"
    if best is None:
        raise ValueError(f"still wrong after {TRIES} tries: {faults}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"source_sha256": key, "source_tokens": size(text), "target": target,
                                "tokens": size(joined(best)), "tries": attempt, "model": MODEL, "effort": EFFORT,
                                "list_price_usd": spent, "cards": best}, indent=1, ensure_ascii=False) + "\n")
    return best


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pool", type=Path)
    ap.add_argument("experiment", type=Path)
    ap.add_argument("--out", required=True)
    ap.add_argument("--budget", type=int, default=16000)
    ap.add_argument("--chunk", type=int, default=6000)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--take", type=int, nargs="*", default=[], help="use the text after these rounds")
    ap.add_argument("--contrast", action="store_true")
    args = ap.parse_args()
    intro = CONTRAST_INTRO if args.contrast else INTRO
    out = args.experiment / args.out
    tasks = yaml.safe_load((args.experiment / "config.yml").read_text())["tasks"]

    def write(folder: Path) -> None:
        text = f"{intro}\n\n{joined(cards)}"
        folder.mkdir(parents=True, exist_ok=True)
        for name in ("summary", *tasks):
            (folder / f"{name}.md").write_text(text)
        print(f"{folder}: {size(text):,} tokens", flush=True)

    room = args.budget - size(intro) - 10
    cards = first_cards(args.pool, args.contrast)
    print(f"round 0: {len(cards)} cards, {size(joined(cards)):,} tokens", flush=True)
    for number in range(1, ROUNDS + 1):
        total = size(joined(cards))
        if total <= room:
            break
        ratio = max(0.5, 0.92 * room / total)  # the last round aims just below the budget
        chunks = chunks_of(cards, args.chunk)
        folder = out / "rounds" / str(number)
        with ThreadPoolExecutor(args.jobs) as threads:
            jobs = [threads.submit(shorten, c, int(ratio * size(joined(c))), folder / f"{n:02d}.json")
                    for n, c in enumerate(chunks, 1)]
            errors = [f"chunk {n}: {job.exception()}" for n, job in enumerate(jobs, 1) if job.exception()]
        if errors:
            sys.exit(f"round {number} is not finished, run this again:\n" + "\n".join(errors))
        cards = [card for job in jobs for card in job.result()]
        print(f"round {number}: {len(chunks)} chunks, aim x{ratio:.2f} -> {len(cards)} cards, "
              f"{size(joined(cards)):,} tokens", flush=True)
        if number in args.take:
            write(out / f"round{number}")
            if number == max(args.take):
                return
    if size(joined(cards)) > room:
        sys.exit(f"still over the budget after {ROUNDS} rounds")
    write(out)


if __name__ == "__main__":
    main()
