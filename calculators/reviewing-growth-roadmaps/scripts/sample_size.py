#!/usr/bin/env python3
"""Can this A/B test finish? Which opportunity is worth most? Standard library only.

Usage: python sample_size.py test --baseline 0.09 --lift 0.2 --weekly 1500 [--arms 2] [--power 0.8] [--alpha 0.05]
       python sample_size.py rank items.json
test: baseline rate 0-1; lift is relative (0.2 = 9% to 10.8%); weekly = people who ENTER the test per week, all arms together.
rank: [{"name": "fix signup", "weekly_entrants": 500, "from": 0.09, "to": 0.18, "margin": 40, "cost": 8000, "confidence": 0.5, "weeks": 26}]
      margin = retained gross margin per extra completion. Net = entrants x (to - from) x margin x weeks x confidence - cost.
"""
import argparse
import json
import math
import sys
from statistics import NormalDist


def per_arm(baseline, lift, power=0.8, alpha=0.05):
    """Two-sided two-proportion sample size per arm (normal approximation)."""
    p1, p2 = baseline, baseline * (1 + lift)
    if not 0 < p1 < 1 or not 0 < p2 < 1 or p1 == p2 or not 0 < power < 1 or not 0 < alpha < 1:
        raise ValueError("rates must stay between 0 and 1, lift not 0, power and alpha between 0 and 1")
    z, m = NormalDist().inv_cdf, (p1 + p2) / 2
    a = z(1 - alpha / 2) * math.sqrt(2 * m * (1 - m)) + z(power) * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return math.ceil(a * a / (p1 - p2) ** 2)


def rank(items):
    out = []
    for x in items:
        if not 0 <= x["confidence"] <= 1 or x["weekly_entrants"] < 0 or x["weeks"] <= 0:
            raise ValueError(f"{x['name']}: confidence 0-1, entrants >= 0, weeks > 0")
        out.append((x["name"], x["weekly_entrants"] * (x["to"] - x["from"]) * x["margin"] * x["weeks"] * x["confidence"] - x["cost"]))
    return sorted(out, key=lambda r: -r[1])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    t = s.add_parser("test")
    for k in ("baseline", "lift", "weekly"):
        t.add_argument("--" + k, type=float, required=True)
    t.add_argument("--arms", type=int, default=2); t.add_argument("--power", type=float, default=0.8); t.add_argument("--alpha", type=float, default=0.05)
    s.add_parser("rank").add_argument("json")
    a = p.parse_args()
    try:
        if a.cmd == "test":
            if a.weekly <= 0 or a.arms < 2:
                raise ValueError("weekly above 0, arms at least 2")
            n = per_arm(a.baseline, a.lift, a.power, a.alpha)
            w = n * a.arms / a.weekly
            print(f"{n:,} per arm, {n * a.arms:,} total = {w:.1f} weeks")
            print("under a month: an A/B test is feasible" if w <= 30 / 7 else "over a month: use a pre/post read (24 hours, 7 and 28 days) or just decide")
        else:
            with open(a.json, encoding="utf-8-sig") as f:
                for n, v in rank(json.load(f)):
                    print(f"{v:+,.0f}  {n}")
    except (OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}")


if __name__ == "__main__":
    main()
