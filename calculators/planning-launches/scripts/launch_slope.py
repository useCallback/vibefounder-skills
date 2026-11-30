#!/usr/bin/env python3
"""Compare the growth slope before and after a launch. Standard library only.

Usage: python launch_slope.py data.csv --launch 2026-03-10 [--skip 2]
CSV columns: date (YYYY-MM-DD), value (for example daily signups).
Slope is the least-squares change in value per day. --skip drops launch day plus the next
N-1 days from the "after" side so the spike is not read as growth (default 2).
"""
import argparse
import csv
import sys
from datetime import date, timedelta


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        if not {"date", "value"} <= set(r.fieldnames or []):
            raise ValueError("CSV needs columns date,value")
        rows = [(date.fromisoformat(x["date"].strip()), float(x["value"])) for x in r]
    if len({d for d, _ in rows}) != len(rows):
        raise ValueError("duplicate dates; give one row per day")
    return sorted(rows)


def slope(rows):
    """Least-squares slope per calendar day; None with fewer than 2 points."""
    if len(rows) < 2:
        return None
    xs = [(d - rows[0][0]).days for d, _ in rows]
    ys = [v for _, v in rows]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


def analyze(rows, launch, skip=2):
    if skip < 0:
        raise ValueError("--skip must be 0 or more")
    before = [r for r in rows if r[0] < launch]
    after = [r for r in rows if r[0] >= launch + timedelta(days=skip)]
    if not before or not after:
        raise ValueError("need rows on both sides of the launch date")
    a, b = slope(before), slope(after)
    return {"n_before": len(before), "n_after": len(after), "slope_before": a, "slope_after": b,
            "change": None if a is None or b is None else b - a,
            "thin": min(len(before), len(after)) < 14}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--launch", required=True); ap.add_argument("--skip", type=int, default=2)
    n = ap.parse_args()
    try:
        r = analyze(read(n.csv), date.fromisoformat(n.launch), n.skip)
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
    for k, v in r.items():
        print(f"{k}: {v}")
    if r["thin"]:
        print("WARNING: fewer than 14 points on one side; weekly rhythm may mislead.")
    print("A change after launch is not proof the launch caused it.")
