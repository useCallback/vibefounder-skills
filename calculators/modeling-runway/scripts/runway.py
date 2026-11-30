#!/usr/bin/env python3
"""Runway, default-alive check and decision dates. Standard library only.

Usage: python runway.py input.json
{"as_of": "2026-12-01", "cash": 1000000, "monthly_revenue": 20000, "monthly_expenses": 120000,
 "monthly_revenue_growth": 0.08, "gross_margin": 1.0, "fundraise_months": 6, "fx_expense_share": 0.0, "fx_shock": 0.0}
Expenses exclude cost of revenue when gross_margin is below 1.
"""
import json
import sys
from datetime import date


def add_months(d, n):
    y, m = divmod(d.month - 1 + n, 12)
    return date(d.year + y, m + 1, 1)


def simulate(cash, rev, exp, growth, margin, limit=120):
    low = cash
    for month in range(1, limit + 1):
        net = rev * margin - exp
        if net >= 0:
            return {"default_alive": True, "months_to_breakeven": month - 1, "lowest_cash": round(low, 2), "cash_out_month": None}
        cash += net
        low = min(low, cash)
        if cash < 0:
            return {"default_alive": False, "months_to_breakeven": None, "lowest_cash": round(low, 2), "cash_out_month": month}
        rev *= 1 + growth
    return {"default_alive": False, "months_to_breakeven": None, "lowest_cash": round(low, 2), "cash_out_month": None}


def flips(cash, rev, exp, g, gm):
    """Growth needed at current cost, and highest cost that works at current growth. None = that lever alone is not enough."""
    def alive(growth, cost):
        return simulate(cash, rev, cost, growth, gm)["default_alive"]

    def edge(ok, bad, good):  # bad fails, good passes
        for _ in range(80):
            mid = (bad + good) / 2
            bad, good = (bad, mid) if ok(mid) else (mid, good)
        return good

    growth = None
    if alive(0, exp):
        growth = 0.0
    elif alive(1, exp):
        growth = round(edge(lambda x: alive(x, exp), 0.0, 1.0), 4)
    good, bad = (exp, max(exp, 1.0) * 2) if alive(g, exp) else (0.0, exp)
    while alive(g, bad) and bad < 1e15:
        bad *= 2
    cost = None if bad >= 1e15 else round(edge(lambda x: alive(g, x), bad, good), 2)
    return {"minimum_monthly_growth_at_current_costs": growth, "maximum_monthly_expenses_at_current_growth": cost}


def run(d):
    cash, rev, exp = float(d["cash"]), float(d["monthly_revenue"]), float(d["monthly_expenses"])
    g, gm = float(d.get("monthly_revenue_growth", 0)), float(d.get("gross_margin", 1))
    share, shock = float(d.get("fx_expense_share", 0)), float(d.get("fx_shock", 0))
    start, lead = date.fromisoformat(d["as_of"]), int(d.get("fundraise_months", 6))
    if min(cash, rev, exp) < 0 or g <= -1 or not 0 <= gm <= 1 or not 0 <= share <= 1 or shock < 0:
        raise ValueError("cash, revenue, expenses, growth, margin or FX input is out of range")
    burn = exp - rev * gm
    cases = {"as_stated": (rev, exp, g), "zero_growth": (rev, exp, min(g, 0)),
             "half_growth_plus_10pct_costs": (rev, exp * 1.1, g / 2 if g > 0 else g)}
    if share and shock:
        cases["fx_shock"] = (rev, exp * (1 + share * shock), g)
    out = {"net_burn": round(burn, 2), "simple_runway_months": None if burn <= 0 else round(cash / burn, 1), "cases": {}}
    for name, (r, e, gr) in cases.items():
        s = simulate(cash, r, e, gr, gm)
        if s["cash_out_month"]:
            s["cash_out_during"] = add_months(start, s["cash_out_month"] - 1).strftime("%Y-%m")
            s["start_raising_or_cutting_by"] = add_months(start, max(0, s["cash_out_month"] - 1 - lead)).isoformat()
        out["cases"][name] = s
    out["to_reach_default_alive"] = flips(cash, rev, exp, g, gm)
    out["assumption"] = "Expenses stay constant. No new funding. Results beyond 120 months are not modeled."
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}")
