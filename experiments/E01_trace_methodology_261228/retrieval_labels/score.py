#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.3.5"]
# ///
"""Coverage and precision of the records that condition B was given (rules: README.md here).

Reads needs.csv, records.csv, the retrieval files of E01_15 and pool.csv. Writes scores.csv (every need against every
given record of its scene) and result.json.
"""
import csv, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "E01_15_main_api" / "notes" / "raw"
rows = lambda name: list(csv.DictReader((HERE / name).open()))  # noqa: E731


def pair(need: dict, fact: dict) -> int:
    if need["kind"] != fact["kind"]:
        return 0
    kind, n, f = need["kind"], need["detail"].split("/"), fact["detail"].split("/")
    if kind == "hold":
        same = f[0] in ("rim", "handle") if n[0] == "mug" else n[0] == f[0]
        return (3 if n[1] == f[1] else 2) if same else 1
    if kind == "set":
        close = {("flat", "hollow"), ("hollow", "flat"), ("flat", "overhang"), ("hollow", "overhang"),
                 ("box", "overhang"), ("overhang", "box")}  # (needed, shown)
        out = 3 if n[0] == f[0] else 2 if (n[0], f[0]) in close else 1
        return min(out, 1) if need["upright"] and not fact["upright"] else out
    if kind == "door":
        return (3 if n[2] == f[2] else 2) if n[:2] == f[:2] else 1
    if kind == "slide":
        return 1 + (n[0] == f[0]) + (n[1] == f[1])
    return 3 if n[0] == f[0] else 2  # button, lever, knob, faucet


needs, facts = defaultdict(list), defaultdict(list)
for r in rows("needs.csv"):
    needs[r["task"]].append(r)
for r in rows("records.csv"):
    facts[r["task"], r["seed"]].append(r)
score = lambda need, rec: max(pair(need, f) for f in facts[rec])  # noqa: E731
pool = sorted(facts)
tokens = {(r["task"], r["seed"]): int(r["md_tokens"]) for r in csv.DictReader((HERE.parent / "pool" / "pool.csv").open())
          if r["chosen"] == "True"}


def measure(task: str, given: list, level: int) -> tuple[float, float, float]:
    best = [max(score(n, r) for r in given) for n in needs[task]]
    good = [max(score(n, r) for n in needs[task]) >= level for r in given]
    size = [tokens[r] for r in given]
    return (np.mean([b >= level for b in best]), np.mean(good), sum(s for s, g in zip(size, good) if g) / sum(size))


def in_budget(task: str, level: int, room: int) -> float:
    """Coverage of records picked one by one for these labels, no longer in all than what B was given."""
    left, got = set(range(len(needs[task]))), 0
    while True:
        gain = {r: {i for i in left if score(needs[task][i], r) >= level} for r in pool if tokens[r] <= room}
        best = max(gain, key=lambda r: (len(gain[r]), -tokens[r]), default=None)
        if best is None or not gain[best]:
            return got / len(needs[task])
        left -= gain[best]; got += len(gain[best]); room -= tokens[best]


out, table, rng = {}, [], np.random.default_rng(0)
given = {t: [[(x["task"], str(x["seed"])) for x in json.loads(p.read_text())["taken"]] for p in sorted(RAW.glob(f"{t}_s*.json"))]
         for t in needs}
for level in (2, 3):
    per = {}
    for t in needs:
        real = np.mean([measure(t, g, level) for g in given[t]], axis=0)
        draws = [measure(t, [pool[i] for i in rng.choice(len(pool), len(given[t][0]), replace=False)], level) for _ in range(1000)]
        per[t] = {"coverage": real[0], "precision": real[1], "precision_tokens": real[2], "ceiling": measure(t, pool, level)[0],
                  "in_budget": in_budget(t, level, sum(tokens[r] for r in given[t][0])), "random": list(np.mean(draws, axis=0))}
    names = list(per)
    boot = rng.integers(0, len(names), (20000, len(names)))
    mean = {}
    for k in ("coverage", "precision", "precision_tokens", "ceiling", "in_budget"):
        v = np.array([per[t][k] for t in names]); mean[k] = v.mean()
        mean[k + "_ci"] = list(np.percentile(v[boot].mean(axis=1), [2.5, 97.5]))
    mean["random"] = list(np.mean([per[t]["random"] for t in names], axis=0))
    out[f"at_least_{level}"] = {"mean": mean, "tasks": per}
for t in needs:
    for p, g in zip(sorted(RAW.glob(f"{t}_s*.json")), given[t]):
        for n in needs[t]:
            table += [[p.stem, n["need"], *r, score(n, r), max(score(n, q) for q in pool)] for r in g]
with (HERE / "scores.csv").open("w") as file:
    w = csv.writer(file, lineterminator="\n"); w.writerow(["scene", "need", "record_task", "record_seed", "score", "best_in_pool"]); w.writerows(table)
(HERE / "result.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
for level, r in out.items():
    m = r["mean"]; print(level, {k: np.round(np.multiply(v, 100), 1).tolist() for k, v in m.items()})
    for t, v in r["tasks"].items():
        print(f"  {t:17}", *(f"{k} {v[k]*100:5.1f}" for k in ("coverage", "precision", "precision_tokens", "ceiling")))
seen = {}
for scene, need, rt, rs, s, top in table:
    k = (scene.rsplit("_s", 1)[0], need); seen.setdefault(k, [0, top]); seen[k][0] = max(seen[k][0], s)
print("needs", len(seen), "covered", sum(v[0] >= 2 for v in seen.values()), "in pool", sum(v[1] >= 2 for v in seen.values()))
for k, v in seen.items():
    if v[0] < 2: print("  not covered:", *k, "| best given", v[0], "| best in pool", v[1])
useless = {(s.rsplit("_s", 1)[0], a, b) for s, n, a, b, *_ in table} - {(s.rsplit("_s", 1)[0], a, b) for s, n, a, b, x, _ in table if x >= 2}
print("given but of no use:", sorted(useless))
print("same records for all seeds:", {t: len({tuple(g) for g in v}) == 1 for t, v in given.items()})
