#!/usr/bin/env python3
"""Growth-rate arithmetic. Standard library only.

Usage: python growth.py rate --current 500 --target 5000 --weeks 8   (needed weekly rate and weekly path)
       python growth.py convert --weekly 5                           (or --monthly 15; percent)
       python growth.py history 100,104,111,109                      (weekly % growth of actual totals)
"""
import argparse
import sys


def weekly_rate(current, target, weeks):
    if current <= 0 or target <= 0:
        raise ValueError("current and target must be above zero; from zero, set absolute weekly counts (1, 2, 4, 8) instead")
    if weeks < 1:
        raise ValueError("weeks must be at least 1")
    return (target / current) ** (1 / weeks) - 1


def path(current, rate, weeks):
    return [current * (1 + rate) ** k for k in range(weeks + 1)]


def convert(weekly=None, monthly=None):
    """Returns (weekly, monthly, yearly multiple). Rates are fractions. Year = 52 weeks = 12 months."""
    base = (1 + weekly) ** 52 if weekly is not None else (1 + monthly) ** 12
    return base ** (1 / 52) - 1, base ** (1 / 12) - 1, base


def history(values):
    if len(values) < 2 or any(v < 0 for v in values):
        raise ValueError("need at least two non-negative values")
    return [None if a == 0 else b / a - 1 for a, b in zip(values, values[1:])]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    r = s.add_parser("rate")
    for k, t in (("current", float), ("target", float), ("weeks", int)):
        r.add_argument("--" + k, type=t, required=True)
    g = s.add_parser("convert").add_mutually_exclusive_group(required=True)
    g.add_argument("--weekly", type=float); g.add_argument("--monthly", type=float)
    s.add_parser("history").add_argument("values")
    a = p.parse_args()
    try:
        if a.cmd == "rate":
            x = weekly_rate(a.current, a.target, a.weeks)
            print(f"needed: {x:.2%} per week")
            for k, v in enumerate(path(a.current, x, a.weeks)):
                print(f"  week {k}: {v:,.0f}")
        elif a.cmd == "convert":
            if min(x for x in (a.weekly, a.monthly) if x is not None) <= -100:
                raise ValueError("rate must be above -100%")
            w, m, y = convert(None if a.weekly is None else a.weekly / 100, None if a.monthly is None else a.monthly / 100)
            print(f"{w:.2%} per week = {m:.2%} per month = {y:,.2f}x per year")
        else:
            for k, v in enumerate(history([float(x) for x in a.values.split(",")]), 1):
                print(f"  week {k}: " + ("n/a (previous week was zero)" if v is None else f"{v:+.1%}"))
    except ValueError as e:
        sys.exit(f"Input error: {e}")


if __name__ == "__main__":
    main()
