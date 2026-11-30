#!/usr/bin/env python3
"""Total and rank waiting time per stage. Standard library only.

Usage: python cycle_time.py items.csv
CSV: first column item, then stage dates in order (YYYY-MM-DD). Blank dates are skipped:
a gap is never spread over neighbouring stages, so items with a blank are left out of those stages.
"""
import csv
import sys
from datetime import date
from statistics import median


def analyze(header, rows):
    if len(header) < 3:
        raise ValueError("need an item column and at least two stage dates")
    stages, skipped = header[1:], 0
    waits = {f"{a} -> {b}": [] for a, b in zip(stages, stages[1:])}
    for n, row in enumerate(rows, 2):
        if not any(c.strip() for c in row):
            continue
        cells = [c.strip() for c in row] + [""] * (len(header) - len(row))
        if len(cells) > len(header):
            raise ValueError(f"line {n}: too many columns")
        try:
            ds = [date.fromisoformat(c) if c else None for c in cells[1:]]
        except ValueError:
            raise ValueError(f"line {n}: dates must be YYYY-MM-DD") from None
        known = [d for d in ds if d]
        if known != sorted(known):
            raise ValueError(f"line {n}: dates must not go backwards")
        for (a, b), x, y in zip(zip(stages, stages[1:]), ds, ds[1:]):
            if x and y:
                waits[f"{a} -> {b}"].append(((y - x).days, cells[0]))
            else:
                skipped += 1
    if not any(waits.values()):
        raise ValueError("no complete stage pairs")
    grand = sum(d for w in waits.values() for d, _ in w)
    out = [{"stage": k, "total": sum(d for d, _ in w), "n": len(w), "median": median(d for d, _ in w) if w else None,
            "longest": max(w) if w else None, "share": sum(d for d, _ in w) / grand if grand else None}
           for k, w in waits.items()]
    return sorted(out, key=lambda r: -r["total"]), skipped


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
            data = list(csv.reader(f))
        if not data:
            raise ValueError("empty file")
        res, gaps = analyze([h.strip() for h in data[0]], data[1:])
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
    for r in res:
        share = "n/a" if r["share"] is None else f"{r['share']:.0%}"
        print(f"{r['stage']}: total {r['total']} days, median {r['median']}, longest {r['longest']}, n={r['n']}, share {share}")
    if gaps:
        print(f"{gaps} stage measurements left out because a date was blank. Totals compare fairly only when n is similar.")
