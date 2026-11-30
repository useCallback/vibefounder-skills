#!/usr/bin/env python3
"""Signup completion by segment with a 70% alert. Standard library only.

Usage: python signup_funnel.py counts.csv [--alert 0.7]
CSV columns: segment,started,completed (one row per channel, device or browser split).
Use one split per file: rows must not overlap, or the total is wrong.
"""
import argparse
import csv
import sys


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        if not {"segment", "started", "completed"} <= set(r.fieldnames or []):
            raise ValueError("CSV needs columns segment,started,completed")
        return [(x["segment"], int(x["started"]), int(x["completed"])) for x in r]


def analyze(rows, alert=0.7):
    if not rows:
        raise ValueError("no rows")
    if not 0 < alert <= 1:
        raise ValueError("--alert must be above 0 and at most 1")
    for s, a, b in rows:
        if a < 0 or b < 0 or b > a:
            raise ValueError(f"{s}: completed must be between 0 and started")
    rows = rows + [("TOTAL", sum(r[1] for r in rows), sum(r[2] for r in rows))]
    return [{"segment": s, "started": a, "completed": b, "rate": b / a if a else None,
             "below_alert": bool(a) and b / a < alert, "thin": a < 30} for s, a, b in rows]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--alert", type=float, default=0.7)
    n = ap.parse_args()
    try:
        out = analyze(read(n.csv), n.alert)
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
    for r in out:
        rate = "no data" if r["rate"] is None else f"{r['rate']:.1%}"
        print(f"{r['segment']}: {r['completed']}/{r['started']} = {rate}"
              + (f" BELOW {n.alert:.0%}" if r["below_alert"] else "") + (" (thin: under 30 started)" if r["thin"] else ""))
