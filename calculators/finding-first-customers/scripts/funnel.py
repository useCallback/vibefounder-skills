#!/usr/bin/env python3
"""Work backwards from a customer goal, or judge funnel data so far. Standard library only.

Plan:  python funnel.py plan --goal 2 --rates 0.5,0.1,0.25,0.1
       (rates: sent->open, open->reply, reply->demo, demo->customer; any number of stages)
Judge: python funnel.py judge --counts 100,40,2,0,0
       (counts per stage starting with messages sent)
"""
import argparse
import math
import sys


def plan(goal, rates):
    if goal <= 0 or not rates or any(not 0 < r <= 1 for r in rates):
        raise ValueError("goal must be positive and every rate in (0, 1]")
    need, out = float(goal), [goal]
    for r in reversed(rates):
        need = need / r
        out.append(math.ceil(need - 1e-9))
    return out[::-1]


def upper_rate(successes, trials):
    """One-sided 95% upper bound on a conversion rate (exact binomial, by bisection)."""
    if trials == 0:
        return 1.0
    lo, hi = successes / trials, 1.0
    for _ in range(80):
        p = (lo + hi) / 2
        cdf = sum(math.comb(trials, k) * p**k * (1 - p) ** (trials - k) for k in range(successes + 1))
        lo, hi = (p, hi) if cdf > 0.05 else (lo, p)
    return hi


def judge(counts):
    if len(counts) < 2 or any(c < 0 for c in counts) or any(b > a for a, b in zip(counts, counts[1:])):
        raise ValueError("counts must be non-negative and never increase")
    return [(a, b, (b / a if a else None), upper_rate(b, a)) for a, b in zip(counts, counts[1:])]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("plan"); a.add_argument("--goal", type=float, required=True); a.add_argument("--rates", required=True)
    b = sub.add_parser("judge"); b.add_argument("--counts", required=True)
    n = ap.parse_args()
    try:
        if n.cmd == "plan":
            print("needed per stage (first = messages to send):", plan(n.goal, [float(x) for x in n.rates.split(",")]))
        else:
            for i, (t, s, r, u) in enumerate(judge([int(x) for x in n.counts.split(",")]), 1):
                shown = "no data" if r is None else f"{r:.1%}"
                print(f"stage {i}: {s}/{t} = {shown}; true rate could be as high as {u:.1%} (95% bound)")
    except ValueError as e:
        sys.exit(f"Input error: {e}")
