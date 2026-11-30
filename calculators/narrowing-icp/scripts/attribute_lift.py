#!/usr/bin/env python3
"""Compare attributes of enthusiasts and non-enthusiasts. Standard library only.

Usage: python attribute_lift.py people.csv [--min 8]
CSV header: enthusiast,<attribute>,<attribute>...  with enthusiast = yes or no. Text values are compared as they are;
empty cells are unknown and left out of that attribute. Groups with fewer than --min known people are flagged (house rule).
lift = share of enthusiasts with the value / share of non-enthusiasts with it.
"""
import argparse
import csv
import json
import sys


def run(rows, minimum=8):
    rows = [{k: (v or "").strip() for k, v in r.items() if k is not None} for r in rows]
    if not rows or "enthusiast" not in rows[0]:
        raise ValueError("need rows with an 'enthusiast' column")
    attrs = [k for k in rows[0] if k != "enthusiast"]
    if not attrs:
        raise ValueError("need at least one attribute column")
    for i, r in enumerate(rows, 2):
        if r["enthusiast"].lower() not in ("yes", "no"):
            raise ValueError(f"line {i}: enthusiast must be yes or no")
    yes = [r for r in rows if r["enthusiast"].lower() == "yes"]
    no = [r for r in rows if r["enthusiast"].lower() == "no"]
    if not yes or not no:
        raise ValueError("need at least one enthusiast and one non-enthusiast")
    out = []
    for a in attrs:
        y, n = [r[a] for r in yes if r[a]], [r[a] for r in no if r[a]]
        for v in sorted(set(y) | set(n)):
            ky, kn = y.count(v), n.count(v)
            sy, sn = ky / len(y) if y else None, kn / len(n) if n else None
            lift = None if sy is None or sn is None else round(sy / sn, 2) if sn else "only enthusiasts"
            out.append({"attribute": a, "value": v, "enthusiasts": f"{ky}/{len(y)}", "others": f"{kn}/{len(n)}", "lift": lift,
                        "gap_pct_points": None if lift is None else round(100 * (sy - sn), 1), "small_sample": min(len(y), len(n)) < minimum})
    out.sort(key=lambda r: -abs(r["gap_pct_points"] or 0))
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("file")
    a.add_argument("--min", type=int, default=8)
    n = a.parse_args()
    try:
        with open(n.file, encoding="utf-8-sig", newline="") as f:
            print(json.dumps(run(list(csv.DictReader(f)), n.min), indent=2))
    except (OSError, ValueError) as e:
        sys.exit(f"error: {e}")
