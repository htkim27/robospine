#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.3.5"]
# ///
"""The comparisons of report_3.html: A, B and the summaries on the same 50 scenes (E01_15 and E01_16).

    experiments/E01_trace_methodology_261228/analyse_main.py

Success, steps and time come from the results.csv files. The rest needs the run folders of this machine: the cost that the
endpoint billed (run.json), whether water or the microwave started (sim/visual.jsonl, the simulator's own switch of what is
shown), how the model itself closed a failed run (finish: stuck or no_budget), and points of the notes that stand unchanged in the run's code (trace.json). Writes report_3_data.json.
"""

from collections import Counter
import csv
import json
from math import comb
from pathlib import Path
import re

import numpy as np

HERE = Path(__file__).resolve().parent
RUNS = HERE.parents[1] / "runs" / HERE.name
CONDITIONS = {"A_none": "E01_15_main_api", "B_raw": "E01_15_main_api", "C1_round2": "E01_15_main_api",
              "C1_round3": "E01_15_main_api", "C2_contrast": "E01_16_contrast_api"}
MAIN = [("C1_round3", "B_raw"), ("C2_contrast", "C1_round3")]  # one main comparison per experiment, as written before
SIDE = {"E01_15": [("B_raw", "A_none"), ("C1_round2", "A_none"), ("C1_round3", "A_none"), ("C1_round2", "B_raw"),
                   ("C1_round2", "C1_round3")],
        "E01_16": [("C2_contrast", "A_none"), ("C2_contrast", "B_raw")]}
FAUCET = ("PreSoakPan", "WashLettuce")
WATER = [0.5, 0.75, 1.0, 0.5]
POINT = re.compile(r"\(\s*-?\d*\.\d{2,}\s*,\s*-?\d*\.\d{2,}\s*,\s*-?\d*\.\d+\s*\)")


def counted(cond: str) -> dict:
    path, out = HERE / CONDITIONS[cond] / "results.csv", {}
    for row in csv.DictReader(path.open()) if path.exists() else ():
        if row["condition"] == cond and row["status"] == "ok" and row["draft"] != "True":
            out.setdefault((row["task"], int(row["seed"])), row)
    return out


def exact(only_a: int, only_b: int) -> float:
    n, k = only_a + only_b, min(only_a, only_b)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0


def paired(a: dict, b: dict) -> dict:
    keys = sorted(set(a) & set(b))
    won = {k: (a[k]["success"] == "True") - (b[k]["success"] == "True") for k in keys}
    tasks = sorted({t for t, _ in keys})
    by_task = np.array([np.mean([v for (t, _), v in won.items() if t == task]) for task in tasks])
    rng = np.random.default_rng(0)
    draws = by_task[rng.integers(0, len(tasks), (20000, len(tasks)))].mean(axis=1) * 100
    plus, minus = sum(v > 0 for v in won.values()), sum(v < 0 for v in won.values())
    return {"pairs": len(keys), "only_first": plus, "only_second": minus, "diff_pp": 100 * (plus - minus) / len(keys),
            "ci_tasks": [float(x) for x in np.percentile(draws, [2.5, 97.5])], "p": exact(plus, minus)}


def holm(found: list[dict]) -> None:
    worst = 0.0
    for place, item in enumerate(sorted(found, key=lambda i: i["p"])):
        worst = max(worst, min(1.0, item["p"] * (len(found) - place)))
        item["p_holm"] = worst


def points(text: str) -> set[str]:
    return {re.sub(r"\s+", "", p) for p in POINT.findall(text)}


def look(cond: str, row: dict) -> dict:
    run = RUNS / CONDITIONS[cond] / row["run"]
    trace, info = json.loads((run / "trace.json").read_text()), json.loads((run / "run.json").read_text())
    shown = [json.loads(line) for line in (run / "sim" / "visual.jsonl").read_text().splitlines()]
    water = [x["step"] for x in shown if x["array"] == "site_rgba" and WATER in x["values"]]
    card = trace["card"] if isinstance(trace["card"], str) else json.dumps(trace["card"])
    notes = card.split("## Notes for this task", 1)[1] if "## Notes for this task" in card else ""
    code = "\n".join(re.findall(r"```python\n(.*?)```", (run / "trace.md").read_text(), re.S))
    said = [c["arguments"] for t in trace["turns"] for c in t["calls"] if c["name"] == "finish"]
    said = json.loads(said[-1]) if said and isinstance(said[-1], str) else said[-1] if said else {}
    end = "success" if row["success"] == "True" else said.get("status") or "steps_out"
    return {"usd": info["api"]["cost_usd"], "end": end, "water_step": water[0] if water else None,
            "copied": len(points(notes) & points(code))}


def main() -> None:
    rows = {c: r for c in CONDITIONS if (r := counted(c))}
    seen = {c: {k: look(c, row) for k, row in r.items()} for c, r in rows.items()}
    out: dict = {"conditions": {}, "tasks": {}, "main": {}, "side": {}}
    for c, r in rows.items():
        num = lambda key: [float(x[key]) for x in r.values()]  # noqa: B023, E731
        out["conditions"][c] = {
            "runs": len(r), "success": sum(x["success"] == "True" for x in r.values()),
            "steps_median": float(np.median(num("step"))), "seconds_median": float(np.median(num("seconds"))),
            "turns_median": float(np.median(num("turns"))), "output_tokens_mean": float(np.mean(num("output_tokens"))),
            "usd": sum(s["usd"] for s in seen[c].values()),
            "water": {t: [sum(s["water_step"] is not None for k, s in seen[c].items() if k[0] == t),
                          sum(k[0] == t for k in r)] for t in FAUCET},
            "water_step_median": float(np.median(w)) if (w := [s["water_step"] for k, s in seen[c].items()
                                                              if k[0] in FAUCET and s["water_step"] is not None]) else None,
            "ends": dict(Counter(s["end"] for s in seen[c].values())),
            "runs_with_copied_points": sum(s["copied"] > 0 for s in seen[c].values()),
            "copied_points": sum(s["copied"] for s in seen[c].values())}
        for (t, s), row in sorted(r.items()):
            out["tasks"].setdefault(t, {}).setdefault(c, {})[s] = row["success"] == "True"
    for a, b in MAIN:
        if a in rows and b in rows:
            out["main"][f"{a} - {b}"] = paired(rows[a], rows[b])
    for name, pairs in SIDE.items():
        found = {f"{a} - {b}": paired(rows[a], rows[b]) for a, b in pairs if a in rows and b in rows}
        if len(found) == len(pairs):
            holm(list(found.values()))
        out["side"][name] = found
    if "A_none" in rows:
        base = {k: s["water_step"] is not None for k, s in seen["A_none"].items() if k[0] in FAUCET}
        for c in rows:
            mine = {k: s["water_step"] is not None for k, s in seen[c].items() if k in base}
            plus, minus = sum(mine[k] and not base[k] for k in mine), sum(base[k] and not mine[k] for k in mine)
            out["conditions"][c]["water_against_A"] = {"only_this": plus, "only_A": minus, "p": exact(plus, minus)}
    (HERE / "report_3_data.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    for c, x in out["conditions"].items():
        print(c, json.dumps(x))
    for t, x in out["tasks"].items():
        print(f"{t:18}", {c: "".join("O" if v else "x" for _, v in sorted(s.items())) for c, s in x.items()})
    for kind in ("main", "side"):
        print(kind, json.dumps(out[kind], indent=1))


if __name__ == "__main__":
    main()
