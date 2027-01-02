#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["tiktoken==0.12.0"]
# ///
"""Freeze the traces of an experiment's counted runs into one file, and measure their lengths.

    experiments/common/bundle_traces.py experiments/E01_.../E01_03_collect

Writes traces.tar.gz (trace.json and trace.md of every counted run, the same bytes every time) and traces.csv (one
line per run: result, size, tokens of trace.md, sha256 of both files) next to the experiment's config.yml. An existing
bundle is never replaced: with one there, its contents are compared with the runs instead.

The tokens are counted with o200k_base, because the tokenizer of Gemini is not public: use them to compare lengths and
to set equal budgets, not as Gemini's own count.
"""

import csv
import gzip
import hashlib
import io
from pathlib import Path
import statistics
import sys
import tarfile

import tiktoken

ROOT = Path(__file__).resolve().parents[2]
FILES = ("trace.json", "trace.md")


def counted(rows: list[dict]) -> list[dict]:
    """The same rule as `exp`: per condition, task and seed the first run without a system error."""
    out: dict = {}
    for row in rows:
        if row["status"] == "ok" and row["draft"] != "True":
            out.setdefault((row["condition"], row["task"], int(row["seed"])), row)
    return [out[key] for key in sorted(out)]


def main() -> None:
    exp = Path(sys.argv[1]).resolve()
    runs = ROOT / "runs" / exp.parent.name / exp.name
    rows = counted(list(csv.DictReader((exp / "results.csv").open())))
    encoding = tiktoken.get_encoding("o200k_base")
    blob, table = io.BytesIO(), []
    with tarfile.open(fileobj=blob, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for row in rows:
            line = {k: row[k] for k in ("run", "condition", "task", "seed", "success", "end", "step", "turns")}
            for name in FILES:
                data = (runs / row["run"] / name).read_bytes()
                info = tarfile.TarInfo(f"{row['run']}/{name}")
                info.size, info.mode = len(data), 0o644
                tar.addfile(info, io.BytesIO(data))
                key = name.replace("trace.", "")
                line[f"{key}_bytes"], line[f"{key}_sha256"] = len(data), hashlib.sha256(data).hexdigest()
                if name == "trace.md":
                    line["md_tokens"] = len(encoding.encode(data.decode(), disallowed_special=()))
            table.append(line)
    packed = gzip.compress(blob.getvalue(), 9, mtime=0)
    target = exp / "traces.tar.gz"
    if target.exists():
        same = gzip.decompress(target.read_bytes()) == blob.getvalue()
        print("the frozen bundle", "equals the runs" if same else "DIFFERS from the runs; it was not touched")
        sys.exit(0 if same else 1)
    target.write_bytes(packed)
    with (exp / "traces.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, table[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)
    print(f"{len(table)} runs, {len(packed) / 1e6:.1f} MB, sha256 {hashlib.sha256(packed).hexdigest()}")
    for name, part in (("all", table), ("success", [r for r in table if r["success"] == "True"]),
                       ("failure", [r for r in table if r["success"] != "True"])):
        if part:
            n = sorted(r["md_tokens"] for r in part)
            print(f"{name}: {len(n)} traces, tokens median {statistics.median(n):.0f}, max {n[-1]}, sum {sum(n)}")


if __name__ == "__main__":
    main()
