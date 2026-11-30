#!/usr/bin/env python3
"""Paul Graham's equity equation: break-even uplift and hire offer. Standard library only.

Usage:
  python equity_trade.py breakeven 0.07
  python equity_trade.py hire input.json
{"improvement": 1.2, "company_profit": 0.5, "annual_cash_cost": 60000, "overhead": 1.5, "valuation": 2000000}
improvement 1.2 means the company becomes 20% more valuable because of the hire.
company_profit 0.5 means the company keeps a 50% margin on the trade. overhead defaults to 1.5.
Set overhead to 1 when annual_cash_cost is already fully loaded.
"""
import json
import math
import sys


def num(v, name):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
        raise ValueError(f"{name} must be a number")
    return float(v)


def breakeven(n):
    n = num(n, "equity fraction")
    if not 0 < n < 1:
        raise ValueError("equity fraction must be between 0 and 1, for example 0.07")
    return 1 / (1 - n) - 1


def hire(d):
    i, profit = num(d["improvement"], "improvement"), num(d["company_profit"], "company_profit")
    cost, over = num(d["annual_cash_cost"], "annual_cash_cost"), num(d.get("overhead", 1.5), "overhead")
    val = num(d["valuation"], "valuation")
    if i <= 1 or profit < 0 or cost < 0 or over < 1 or val <= 0:
        raise ValueError("need improvement > 1, profit and cost >= 0, overhead >= 1, valuation > 0")

    def offer(x):
        return ((x - 1) / x) / (1 + profit) - cost * over / val
    ceiling = (i - 1) / i
    return {"break_even_equity_pct": round(100 * ceiling, 2),
            "after_company_profit_pct": round(100 * ceiling / (1 + profit), 2),
            "cash_cost_pct_of_value": round(100 * cost * over / val, 2),
            "equity_offer_pct": round(100 * offer(i), 2),
            "cash_alone_exceeds_value": offer(i) < 0,
            "sensitivity": [{"improvement": round(x, 3), "equity_offer_pct": round(100 * offer(x), 2)}
                            for x in (1 + (i - 1) * f for f in (0.5, 0.75, 1, 1.25, 1.5))]}


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("breakeven", "hire"):
        sys.exit(__doc__)
    try:
        if sys.argv[1] == "breakeven":
            r = {"required_improvement_pct": round(100 * breakeven(float(sys.argv[2])), 2)}
        else:
            with open(sys.argv[2], encoding="utf-8") as f:
                r = hire(json.load(f))
        print(json.dumps(r, indent=2))
    except (KeyError, ValueError, TypeError, OSError, AttributeError) as e:
        sys.exit(f"Input error: {e!r}")
