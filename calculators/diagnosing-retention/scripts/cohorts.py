#!/usr/bin/env python3
"""Cohort retention from an event log. Standard library only.

Usage: python cohorts.py events.csv --period week|month [--end YYYY-MM-DD]
CSV columns: user_id,date  (one row per VALUE event, dates as YYYY-MM-DD)
A cohort is the period of a user's first value event. Incomplete periods are dropped.
"""
import argparse
import csv
import sys
from collections import defaultdict
from datetime import date, timedelta


def idx(d, period):
    return d.year * 12 + d.month - 1 if period == "month" else (d.toordinal() - 1) // 7


def last_complete(end, period):
    nxt = end + timedelta(days=1)
    return idx(end, period) if idx(nxt, period) != idx(end, period) else idx(end, period) - 1


def analyze(rows, period, end):
    seen = defaultdict(set)
    for uid, d in rows:
        if d <= end:
            seen[uid].add(idx(d, period))
    last = last_complete(end, period)
    cohorts = defaultdict(list)
    for uid, ps in seen.items():
        if min(ps) <= last:
            cohorts[min(ps)].append(ps)
    table = []
    for c in sorted(cohorts):
        users = cohorts[c]
        counts = [sum(1 for ps in users if c + k in ps) for k in range(last - c + 1)]
        table.append((c, len(users), counts))
    curve = []
    for k in range(max((len(t[2]) for t in table), default=0)):
        elig = [t for t in table if len(t[2]) > k]
        n = sum(t[1] for t in elig)
        curve.append((k, n, sum(t[2][k] for t in elig) / n))
    return table, curve


def verdict(table, curve):
    """Compare one fixed set of older cohorts over the last three periods, so cohort mix cannot fake flatness."""
    for horizon in range(len(curve) - 1, 3, -1):
        elig = [t for t in table if len(t[2]) > horizon]
        n = sum(t[1] for t in elig)
        if n < 30:
            continue
        r = [sum(t[2][k] for t in elig) / n for k in range(horizon - 3, horizon + 1)]
        if r[-1] == 0:
            return f"reached zero by period {horizon} (n={n})"
        drop = (r[0] - r[-1]) / r[0] if r[0] else 1
        label = "rising" if drop < -0.05 else "looks flat" if drop <= 0.10 else "still falling"
        return f"{label}: periods {horizon-3}-{horizon} = " + ", ".join(f"{x:.0%}" for x in r) + f" (same {n} users)"
    return "not enough data: need at least 30 users observed for 5 or more complete periods"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv"); p.add_argument("--period", choices=["week", "month"], required=True); p.add_argument("--end")
    a = p.parse_args()
    try:
        with open(a.csv, encoding="utf-8-sig", newline="") as f:
            rows = [(r["user_id"], date.fromisoformat(r["date"][:10])) for r in csv.DictReader(f)]
        if not rows:
            raise ValueError("no rows")
        end = date.fromisoformat(a.end) if a.end else max(d for _, d in rows)
    except (OSError, KeyError, ValueError) as e:
        sys.exit(f"Input error: {e}")
    table, curve = analyze(rows, a.period, end)
    print("cohort,size," + ",".join(f"p{k}" for k in range(len(curve))))
    for c, n, counts in table:
        label = f"{c // 12}-{c % 12 + 1:02d}" if a.period == "month" else date.fromordinal(c * 7 + 1).isoformat()
        print(f"{label},{n}," + ",".join(f"{x / n:.0%}" for x in counts))
    print("\npooled curve (eligible users differ by column):")
    for k, n, r in curve:
        print(f"  p{k}: {r:.0%} (n={n})")
    print("\nshape:", verdict(table, curve))


if __name__ == "__main__":
    main()
