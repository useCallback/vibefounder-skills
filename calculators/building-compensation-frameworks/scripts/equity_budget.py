#!/usr/bin/env python3
"""Check planned grants and salaries against levels, pool and early-hire caps. Standard library only.

Usage: python equity_budget.py input.json
{"pool_pct": 10, "already_granted_pct": 0,
 "levels": {"L2": {"salary": [90000, 120000], "equity_pct": [0.3, 0.8]}},
 "hires": [{"name": "hire 1", "level": "L2", "salary": 100000, "equity_pct": 0.5}]}
Percent means percent of the fully diluted company, not percent of the pool. List hires in
start order, including existing employees only if their grants are not in already_granted_pct.
"""
import json
import sys
from decimal import Decimal, InvalidOperation


def dec(v, name):
    if isinstance(v, bool):
        raise ValueError(f"{name} must be a number")
    x = Decimal(str(v))
    if not x.is_finite() or x < 0:
        raise ValueError(f"{name} must be 0 or more")
    return x


def run(d):
    pool, used = dec(d["pool_pct"], "pool_pct"), dec(d.get("already_granted_pct", 0), "already_granted_pct")
    if pool > 100 or used > pool:
        raise ValueError("pool_pct cannot exceed 100, and already granted cannot exceed the pool")
    levels = d["levels"]
    for name, lv in levels.items():
        for k in ("salary", "equity_pct"):
            lo, hi = (dec(x, f"{name} {k}") for x in lv[k])
            if lo > hi:
                raise ValueError(f"{name} {k} band is reversed")
    rows, grants, first_over = [], [], None
    for h in d["hires"]:
        if h["level"] not in levels:
            raise ValueError(f"unknown level {h['level']} for {h['name']}")
        eq, sal = dec(h["equity_pct"], "equity_pct"), dec(h["salary"], "salary")
        flags = []
        for k, v in (("salary", sal), ("equity_pct", eq)):
            lo, hi = (dec(x, k) for x in levels[h["level"]][k])
            if v < lo:
                flags.append(f"{k} below band")
            elif v > hi:
                flags.append(f"{k} above band")
        used += eq
        grants.append(eq)
        if used > pool and first_over is None:
            first_over = h["name"]
        rows.append({"name": h["name"], "level": h["level"], "pool_left_pct": str(pool - used), "explain": flags})
    five, ten = sum(grants[:5], Decimal(0)), sum(grants[:10], Decimal(0))
    return {"hires": rows, "pool_exhausted_at": first_over, "pool_left_pct": str(pool - used),
            "listed_first_5_total_pct": str(five), "listed_first_10_total_pct": str(ten),
            "above_8pct_first_5": five > 8, "above_10pct_first_10": ten > 10,
            "note": "The 8% and 10% lines are US rules of thumb, not limits. They cover only listed hires."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, InvalidOperation, OSError, AttributeError) as e:
        sys.exit(f"Input error: {e!r}")
