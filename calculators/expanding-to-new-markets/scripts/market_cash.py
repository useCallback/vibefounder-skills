#!/usr/bin/env python3
"""Cash needed to open markets (countries or cities), with overrun stress. Standard library only.

Usage: python market_cash.py input.json
{"launch_cost": 50000, "monthly_contribution": [-10000, -5000, 0, 5000, 10000], "markets": 3, "every_months": 4,
 "horizon": 36, "overruns": [0, 0.5, 1.0]}
monthly_contribution = contribution by market age (month 1, 2, ...); the last value repeats.
An overrun raises launch cost and loss-making months only; it does not change profitable months.
"""
import json
import sys


def contribution(d, age, over):
    m = d["monthly_contribution"]
    x = m[min(age, len(m)) - 1]
    return x * (1 + over) if x < 0 else x


def one_market(d, over=0.0):
    """Month in which one market's cumulative cash returns to zero, or None."""
    cash = -d["launch_cost"] * (1 + over)
    for age in range(1, d["horizon"] + 1):
        cash += contribution(d, age, over)
        if cash >= 0:
            return age
    return None


def portfolio(d, over=0.0):
    """(lowest cumulative cash, month of low, final cash). Launch cost is paid at the start of the launch month."""
    cash, low, low_m = 0.0, 0.0, 0
    for t in range(1, d["horizon"] + 1):
        ages = [t - k * d["every_months"] for k in range(d["markets"])]
        cash -= sum(d["launch_cost"] * (1 + over) for a in ages if a == 1)
        if cash < low:
            low, low_m = cash, t
        cash += sum(contribution(d, a, over) for a in ages if a >= 1)
        if cash < low:
            low, low_m = cash, t
    return low, low_m, cash


def check(d):
    if not d["monthly_contribution"] or d["launch_cost"] < 0 or d["markets"] < 1 or d["every_months"] < 0 or d["horizon"] < 1:
        raise ValueError("need monthly_contribution, launch_cost >= 0, markets >= 1, every_months >= 0, horizon >= 1")
    if (d["markets"] - 1) * d["every_months"] >= d["horizon"]:
        raise ValueError("horizon is too short to include the last launch")


def main():
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            d = json.load(f)
        check(d)
    except (IndexError, OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}\n{__doc__}")
    for o in d.get("overruns", [0, 0.5, 1.0]):
        low, m, end = portfolio(d, o)
        print(f"overrun {o:.0%}: one market pays back in month {one_market(d, o) or 'none within horizon'}; "
              f"all markets: lowest cash {low:,.0f} in month {m}, after {d['horizon']} months {end:,.0f}")


if __name__ == "__main__":
    main()
