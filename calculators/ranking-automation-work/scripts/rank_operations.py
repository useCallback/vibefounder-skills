#!/usr/bin/env python3
"""Rank operations by minutes saved = count x minutes x automatable share. Standard library only.

Usage: python rank_operations.py operations.csv [--top 20]
CSV columns: operation,count,minutes,automatable (share 0 to 1; a blank share stops the run).
"""
import argparse
import csv
import math
import sys


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        if not {"operation", "count", "minutes", "automatable"} <= set(r.fieldnames or []):
            raise ValueError("CSV needs columns operation,count,minutes,automatable")
        return list(r)


def rank(rows):
    out, seen = [], set()
    for n, x in enumerate(rows, 2):
        try:
            c, m, s = (float(x[k]) for k in ("count", "minutes", "automatable"))
        except (TypeError, ValueError):
            raise ValueError(f"line {n}: count, minutes and automatable must be numbers") from None
        if not all(map(math.isfinite, (c, m, s))) or c < 0 or m < 0 or not 0 <= s <= 1:
            raise ValueError(f"line {n}: count and minutes must be 0 or more, automatable 0 to 1")
        if x["operation"] in seen:
            raise ValueError(f"line {n}: duplicate operation {x['operation']}")
        seen.add(x["operation"])
        out.append({"operation": x["operation"], "handled": c * m, "saved": c * m * s})
    if not out:
        raise ValueError("no rows")
    return sorted(out, key=lambda r: (-r["saved"], r["operation"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--top", type=int, default=20)
    n = ap.parse_args()
    try:
        if n.top < 1:
            raise ValueError("--top must be at least 1")
        res = rank(read(n.csv))
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
    total = sum(r["handled"] for r in res)
    for i, r in enumerate(res[:n.top], 1):
        print(f"{i}. {r['operation']}: {r['saved']:g} min saved of {r['handled']:g} handled")
    print(f"All operations: {total:g} handled minutes. Saved minutes are an upper estimate; review time is not subtracted.")
