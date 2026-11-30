#!/usr/bin/env python3
"""Rank outcomes by gap = mean importance - mean satisfaction, per segment. Standard library only.

Usage: python outcome_gap.py answers.csv [--min 5]
CSV columns: respondent,segment,outcome,importance,satisfaction (both 1-5; blank rating = row skipped and counted).
"""
import argparse
import csv
import sys
from collections import defaultdict

COLS = {"respondent", "segment", "outcome", "importance", "satisfaction"}


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        if not COLS <= set(r.fieldnames or []):
            raise ValueError("CSV needs columns respondent,segment,outcome,importance,satisfaction")
        return list(r)


def analyze(rows, minimum=5):
    groups, skipped, seen = defaultdict(list), 0, set()
    for n, x in enumerate(rows, 2):
        if not (x["importance"] or "").strip() or not (x["satisfaction"] or "").strip():
            skipped += 1
            continue
        try:
            i, s = float(x["importance"]), float(x["satisfaction"])
        except ValueError:
            raise ValueError(f"line {n}: ratings must be numbers") from None
        if not (1 <= i <= 5 and 1 <= s <= 5):
            raise ValueError(f"line {n}: ratings must be 1-5")
        key = (x["respondent"], x["segment"], x["outcome"])
        if key in seen:
            raise ValueError(f"line {n}: {x['respondent']} rated {x['outcome']} twice")
        seen.add(key)
        groups[(x["segment"], x["outcome"])].append((i, s))
    if not groups:
        raise ValueError("no complete ratings")
    out = []
    for (seg, o), v in groups.items():
        imp, sat = (sum(a) / len(v) for a in zip(*v))
        out.append({"segment": seg, "outcome": o, "importance": imp, "satisfaction": sat, "gap": imp - sat,
                    "n": len(v), "weak": len(v) < minimum})
    return sorted(out, key=lambda r: (r["weak"], -r["gap"], r["segment"])), skipped


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--min", type=int, default=5)
    n = ap.parse_args()
    try:
        res, skip = analyze(read(n.csv), n.min)
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
    for r in res:
        print(f"{r['segment']} | {r['outcome']} | importance {r['importance']:.2f} | satisfaction {r['satisfaction']:.2f}"
              f" | gap {r['gap']:+.2f} | n={r['n']}" + (" WEAK: do not rank" if r["weak"] else ""))
    print(f"Skipped rows with a blank rating: {skip}")
