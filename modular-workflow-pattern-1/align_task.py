#!/usr/bin/env python3
import argparse, os, sys, time
from pathlib import Path

def parse_args(argv):
    p = argparse.ArgumentParser(description="Run a single align task.")
    # Base CLI (passed through by RepeatMasker)
    p.add_argument("--sequence", required=True, action="append",
                   help="May be provided twice (file path then task label).")
    p.add_argument("--project_dir", required=True)
    p.add_argument("--species", required=True)
    # Task-specific params
    p.add_argument("--family", required=True)
    # The task record reuses --sequence as a label; we accept multiple occurrences.
    return p.parse_args(argv)

def main(argv=None):
    ns = parse_args(sys.argv[1:] if argv is None else argv)

    # Handle double --sequence: first is the file path (from base CLI), last is the task label
    seq_values = ns.sequence
    seq_path = Path(seq_values[0])
    seq_label = seq_values[-1]

    proj = Path(ns.project_dir)
    outdir = proj / "results" / "ALIGN"
    outdir.mkdir(parents=True, exist_ok=True)

    out = outdir / f"{ns.family}__{seq_label}.txt"
    out.write_text(
        f"family={ns.family}\nlabel={seq_label}\nseq_file={seq_path}\nspecies={ns.species}\nwhen={time.time()}\n",
        encoding="utf-8"
    )
    print(f"[ALIGN] Wrote {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
