#!/usr/bin/env python3
import argparse, json, sys
from pathlib import Path

def parse_args(argv):
    p = argparse.ArgumentParser(description="Generate alignment task list.")
    p.add_argument("--sequence", required=True)
    p.add_argument("--project_dir", required=True)
    p.add_argument("--species", required=True)
    p.add_argument("--families", type=int, default=3,
                   help="Number of toy families to create (default: 3).")
    return p.parse_args(argv)

def main(argv=None):
    ns = parse_args(sys.argv[1:] if argv is None else argv)

    proj = Path(ns.project_dir)
    proj.mkdir(parents=True, exist_ok=True)

    sample = Path(ns.sequence).stem or "seq"
    tasks = [{"family": f"fam_{i+1}", "sequence": sample} for i in range(ns.families)]

    out_json = proj / "align_tasks.json"
    out_json.write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out_json} with {len(tasks)} task(s).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
