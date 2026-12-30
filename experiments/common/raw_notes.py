#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write a notes file that gives past traces to the model as they are.

    experiments/common/raw_notes.py --out .../notes/trace/TurnOnSinkFaucet.md --intro "..." E01_03_collect/<run> ...

The traces come from the frozen bundles (traces.tar.gz), whole and unchanged, in the order given. Nothing is added but
the intro and a line around each trace. An existing file is not replaced. `--without-report` leaves out the last section
("After the episode"): what the model wrote about the episode once it was over.
"""

import argparse
from pathlib import Path
import sys
import tarfile

ROOT = Path(__file__).resolve().parents[1]


REPORT = "\n## After the episode\n"


def trace_of(name: str) -> str:
    experiment, run = name.split("/")
    bundle = next(ROOT.glob(f"E*/{experiment}/traces.tar.gz"))
    with tarfile.open(bundle) as tar:
        return tar.extractfile(f"{run}/trace.md").read().decode()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--intro", required=True)
    ap.add_argument("--without-report", action="store_true")
    ap.add_argument("traces", nargs="+", metavar="EXPERIMENT/RUN")
    args = ap.parse_args()
    parts = [args.intro.strip()]
    for number, name in enumerate(args.traces, 1):
        text = trace_of(name)
        if args.without_report:
            if text.count(REPORT) != 1:
                sys.exit(f"{name}: {text.count(REPORT)} closing reports, expected one")
            text = text.split(REPORT)[0]
        parts.append(f"<record number=\"{number}\">\n{text.strip()}\n</record>")
    text = "\n\n".join(parts) + "\n"
    if args.out.exists() and args.out.read_text() != text:
        sys.exit(f"{args.out} exists and differs; experience that runs were given is not replaced")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text)
    print(f"{args.out}: {len(args.traces)} traces, {len(text):,} characters")


if __name__ == "__main__":
    main()
