#!/usr/bin/env python3
"""Break-even ("ramen") revenue and whether cash lasts until then. Standard library only.

Usage: python ramen.py input.json
{"living_costs": 4000, "fixed_costs": 2000, "contribution_margin": 0.8, "cash": 30000,
 "product_revenue": 3000, "service_revenue": 1500, "product_growth": 0.08, "outside_income": 0}
Monthly figures in one currency. living_costs = real costs of all founders, including tax they must pay.
contribution_margin applies to product and service revenue. Service revenue is held flat.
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
    margin = num(d, "contribution_margin", 0, 1, open_lo=True)
    need = num(d, "living_costs") + num(d, "fixed_costs") - num(d, "outside_income", default=0)
    product, service = num(d, "product_revenue", default=0), num(d, "service_revenue", default=0)
    g, cash = num(d, "product_growth", -1, 5, 0), num(d, "cash", default=0)
    required = max(0.0, need / margin)
    out = {"required_monthly_revenue": round(required, 2), "current_monthly_revenue": round(product + service, 2),
           "gap": round(max(0.0, required - product - service), 2),
           "product_share_of_revenue": round(product / (product + service), 4) if product + service else None,
           "covered_by_product_alone": product >= required}
    p, low = product, cash
    for month in range(0, 121):
        net = (p + service) * margin - need
        if net >= -1e-9:
            out.update(months_until_covered=month, lowest_cash=round(low, 2), cash_lasts=True)
            return out
        cash += net
        low = min(low, cash)
        if cash < 0:
            out.update(months_until_covered=None, lowest_cash=round(low, 2), cash_lasts=False, cash_out_in_month=month + 1)
            return out
        p *= 1 + g
    out.update(months_until_covered=None, lowest_cash=round(low, 2), cash_lasts=None)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
