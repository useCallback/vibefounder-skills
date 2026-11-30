#!/usr/bin/env python3
"""Milestone-based raise tiers and dilution. Standard library only.

Usage: python round_size.py input.json
{
 "cost_per_headcount_month": 9000, "raise_buffer_months": 6,
 "tiers": [{"name": "small", "milestones": [{"name": "pilot live", "headcount_months": 24, "other_cost": 20000}],
            "ending_net_burn": 40000, "cash_available": 50000, "expected_collections": 0, "pre_money": 4000000}],
 "upper_bound": {"hires": 20, "cost_per_month": 15000, "months": 18, "special_costs": 0}
}
Need = milestone costs + ending_net_burn x buffer - cash_available - expected_collections.
headcount_months covers founders plus hires. Count expected_collections only if contracted.
A tier with no pre_money gets no dilution figure. next_pre_money_at_least uses step_up (default 5/3, from
Graham's example that a 30M post-money needs at least 50M pre-money next).
"""
import json
import math
import sys


def num(d, key, lo=0.0, hi=math.inf, default=None, open_lo=False):
    v = d.get(key, default)
    if v is None:
        raise ValueError(f"{key} is missing")
    v = float(v)
    if not math.isfinite(v) or v < lo or v > hi or (open_lo and v == lo):
        raise ValueError(f"{key} is out of range: {v}")
    return v


def run(d):
    out = {"tiers": []}
    for t in d.get("tiers", []):
        cost = num(d, "cost_per_headcount_month", open_lo=True)
        rows = [{"milestone": m["name"], "cost": round(num(m, "headcount_months", default=0) * cost + num(m, "other_cost", default=0), 2)}
                for m in t.get("milestones", [])]
        work = sum(r["cost"] for r in rows)
        buffer = num(t, "ending_net_burn", default=0) * num(d, "raise_buffer_months", default=6)
        need = max(0.0, work + buffer - num(t, "cash_available", default=0) - num(t, "expected_collections", default=0))
        row = {"name": t["name"], "milestones": rows, "milestone_cost": round(work, 2), "buffer_cost": round(buffer, 2), "raise_needed": round(need, 2)}
        if t.get("pre_money") is not None and need > 0:
            pre = num(t, "pre_money", open_lo=True)
            row["dilution_pct"] = round(100 * need / (pre + need), 2)
            row["post_money"] = round(pre + need, 2)
            row["next_pre_money_at_least"] = round((pre + need) * num(d, "step_up", 1, 10, 5 / 3))
        out["tiers"].append(row)
    if "upper_bound" in d:
        u = d["upper_bound"]
        out["upper_bound"] = round(num(u, "hires") * num(u, "cost_per_month") * num(u, "months") + num(u, "special_costs", default=0), 2)
    if not out["tiers"] and "upper_bound" not in out:
        raise ValueError("give tiers or upper_bound")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
