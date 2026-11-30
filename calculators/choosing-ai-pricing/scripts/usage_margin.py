#!/usr/bin/env python3
"""Margin stress test for usage-heavy plans. Standard library only.

Usage: python usage_margin.py input.json
{"plan": {"base": 50, "included": 1000, "overage": 0.05, "cap": null}, "cost_per_unit": 0.02, "fixed_cost_per_customer": 2,
 "usage": [200, 900, 1500, 12000], "cost_multipliers": [1, 1.5, 2]}
usage = real monthly units per customer (best), or a guess {"median": 500, "p95": 8000, "n": 5000, "seed": 1} (lognormal).
cap = units served per customer per month; use above it is not served. Use cash prices for cost, not free credits.
"""
import json
import math
import random
import statistics as st
import sys


def usage(u):
    if isinstance(u, list):
        if not u or any(x < 0 for x in u):
            raise ValueError("usage list must be non-empty and non-negative")
        return u
    if not 0 < u["median"] < u["p95"] or u["n"] < 1:
        raise ValueError("need 0 < median < p95 and n >= 1")
    mu, sigma = math.log(u["median"]), math.log(u["p95"] / u["median"]) / st.NormalDist().inv_cdf(0.95)
    r = random.Random(u.get("seed", 1))
    return [r.lognormvariate(mu, sigma) for _ in range(u["n"])]


def customer(units, plan, cost, fixed):
    """(revenue, margin) for one customer in one month."""
    served = min(units, plan["cap"]) if plan.get("cap") is not None else units
    rev = plan["base"] + max(0, served - plan.get("included", 0)) * plan.get("overage", 0)
    return rev, rev - served * cost - fixed


def stress(d, mult):
    rows = [customer(u, d["plan"], d["cost_per_unit"] * mult, d.get("fixed_cost_per_customer", 0)) for u in usage(d["usage"])]
    rev, mar = sum(r for r, _ in rows), sum(m for _, m in rows)
    return {"revenue": rev, "margin": mar, "gm": mar / rev if rev else None,
            "losing": sum(m < 0 for _, m in rows), "n": len(rows), "worst": min(m for _, m in rows)}


def main():
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            d = json.load(f)
        res = [(m, stress(d, m)) for m in d.get("cost_multipliers", [1, 1.5, 2])]
    except (IndexError, OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}\n{__doc__}")
    for m, r in res:
        gm = "n/a" if r["gm"] is None else f"{r['gm']:.0%}"
        print(f"cost x{m}: gross margin {gm}; {r['losing']}/{r['n']} customers lose money; worst customer {r['worst']:,.2f}/month")


if __name__ == "__main__":
    main()
