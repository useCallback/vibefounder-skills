#!/usr/bin/env python3
"""Month-by-month commission: pay only on collected cash above the rep's cost. Standard library only.

Usage: python commission.py input.json
{"monthly_rep_cost": 10000, "rate": 0.2, "period": "year",
 "scenarios": {"target": {"collected": [0, 15000, 30000], "signed": [40000, 20000, 0]}}}
rep cost = salary plus employer-paid benefits and taxes. period "year": the rep must cover cost
accumulated since month 1. period "month": cost resets each month. signed is optional and only
compares the cash timing. One number per month. No clawback, draw, cap or tax modeled.
"""
import json
import math
import sys


def nums(xs, name):
    if not isinstance(xs, list) or not xs:
        raise ValueError(f"{name} must be a non-empty list")
    for x in xs:
        if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0:
            raise ValueError(f"{name} must hold numbers of 0 or more")
    return xs


def payouts(base, cost, rate, period):
    if period == "month":
        return [round(max(0, b - cost) * rate, 2) for b in base]
    out, total, paid = [], 0.0, 0.0
    for i, b in enumerate(base, 1):
        total += b
        earned = max(0, total - cost * i) * rate
        pay = max(0, earned - paid)  # a later slow month never takes money back
        paid += pay
        out.append(round(pay, 2))
    return out


def run(d):
    (cost, rate), period = nums([d["monthly_rep_cost"], d["rate"]], "cost and rate"), d.get("period", "year")
    if rate > 1 or period not in ("year", "month"):
        raise ValueError("rate must be 0 to 1 (0.2 = 20%), period must be year or month")
    if not d.get("scenarios"):
        raise ValueError("scenarios must list at least one case")
    out = {}
    for name, s in d["scenarios"].items():
        col = nums(s["collected"], "collected")
        pay = payouts(col, cost, rate, period)
        r = {"payout_by_month": pay, "total_payout": round(sum(pay), 2), "collected": round(sum(col), 2),
             "cash_left_after_rep_cost_and_payout": round(sum(col) - cost * len(col) - sum(pay), 2)}
        r["total_rep_cost_pct_of_collected"] = round(100 * (cost * len(col) + sum(pay)) / sum(col), 1) if sum(col) else None
        if "signed" in s:
            sg = nums(s["signed"], "signed")
            if len(sg) != len(col):
                raise ValueError("signed and collected need the same number of months")
            p2 = payouts(sg, cost, rate, period)
            r["payout_if_paid_on_signature"] = p2
            gap, worst = 0.0, 0.0
            for b, c in zip(p2, pay):
                gap += b - c
                worst = max(worst, gap)
            r["extra_cash_advanced_if_paid_on_signature"] = round(worst, 2)
        out[name] = r
    return {"scenarios": out, "note": "Commission and wage law varies. Not reviewed by a lawyer or CPA."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError, AttributeError) as e:
        sys.exit(f"Input error: {e!r}")
