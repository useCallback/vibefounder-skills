#!/usr/bin/env python3
"""Back-test new plans on real usage and find bill shock. Standard library only.

Usage: python backtest.py usage.csv plans.json [--shock 0.25]
usage.csv: customer,units,current_bill   (same month)
plans.json: [{"name": "Pro", "base": 49, "included": 1000, "overage": 0.05, "max_units": null}]
Each customer is put on the cheapest plan that fits. max_units = hard limit of the plan. A flat plan has overage 0.
"""
import argparse
import csv
import json
import sys


def bill(plan, units):
    if plan.get("max_units") is not None and units > plan["max_units"]:
        return None
    return plan["base"] + max(0, units - plan.get("included", 0)) * plan.get("overage", 0)


def backtest(rows, plans, shock=0.25):
    if not plans or not rows:
        raise ValueError("need at least one plan and one customer")
    out = []
    for r in rows:
        u, cur = float(r["units"]), float(r["current_bill"])
        if u < 0 or cur < 0:
            raise ValueError(f"{r['customer']}: units and current_bill must be >= 0")
        opts = [(bill(p, u), p["name"]) for p in plans if bill(p, u) is not None]
        new, name = min(opts) if opts else (None, "no plan fits")
        change = None if new is None or cur == 0 else new / cur - 1
        out.append({"customer": r["customer"], "current": cur, "new": new, "plan": name, "change": change,
                    "shock": new is not None and ((change is not None and change > shock) or (cur == 0 and new > 0))})
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("usage"); p.add_argument("plans"); p.add_argument("--shock", type=float, default=0.25)
    a = p.parse_args()
    try:
        with open(a.usage, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        with open(a.plans, encoding="utf-8-sig") as f:
            plans = json.load(f)
        res = backtest(rows, plans, a.shock)
    except (OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}")
    fit = [r for r in res if r["new"] is not None]
    old, new = sum(r["current"] for r in fit), sum(r["new"] for r in fit)
    print(f"revenue {old:,.0f} -> {new:,.0f}" + (f" ({new / old - 1:+.0%})" if old else "") + " if nobody leaves or changes usage")
    for pl in plans:
        print(f"  {pl['name']}: {sum(r['plan'] == pl['name'] for r in res)} customers")
    for r in res:
        if r["new"] is None:
            print(f"  check {r['customer']}: no plan fits")
    for r in sorted((r for r in res if r["shock"]), key=lambda r: r["current"] - r["new"]):
        print(f"  check {r['customer']}: {r['current']:,.2f} -> {r['new']:,.2f} ({r['plan']})")


if __name__ == "__main__":
    main()
