#!/usr/bin/env python3
"""Rank waitlist applicants: score = fit x pain x effort, each 0-5. Standard library only.

Usage: python score_invites.py waitlist.csv --batch 10
CSV columns: id,fit,pain,effort. Blank or bad scores stop the run; nothing is guessed.
"""
import argparse
import csv
import sys

KEYS = ("fit", "pain", "effort")


def read(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        r = csv.DictReader(f)
        if not {"id", *KEYS} <= set(r.fieldnames or []):
            raise ValueError("CSV needs columns id,fit,pain,effort")
        return list(r)


def rank(rows):
    out, seen = [], set()
    for i, x in enumerate(rows, 2):
        if x["id"] in seen:
            raise ValueError(f"line {i}: duplicate id {x['id']}")
        seen.add(x["id"])
        try:
            v = [float(x[k]) for k in KEYS]
        except (TypeError, ValueError):
            raise ValueError(f"line {i}: scores must be numbers 0-5") from None
        if any(not 0 <= s <= 5 for s in v):
            raise ValueError(f"line {i}: scores must be 0-5")
        out.append((x["id"], v[0] * v[1] * v[2]))
    return sorted(out, key=lambda t: (-t[1], t[0]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--batch", type=int, default=10)
    n = ap.parse_args()
    try:
        if n.batch < 1:
            raise ValueError("--batch must be at least 1")
        ranked = rank(read(n.csv))
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
    for i, (who, s) in enumerate(ranked[:n.batch], 1):
        print(f"{i}. {who}: {s:g}" + (" (zero: read by hand)" if s == 0 else ""))
    if len(ranked) > n.batch and ranked[n.batch - 1][1] == ranked[n.batch][1]:
        print("Note: the cut falls inside a tie; choose between tied people by hand.")
    print("Ranking aid only. Read each answer before inviting.")
