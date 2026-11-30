#!/usr/bin/env python3
"""Simulate a one-metric commission plan. Standard library only, no network.

Usage: python payouts.py plan.json
{"base": 80000, "variable": 80000, "quota": 800000,
 "tiers": [{"up_to": 1.0, "multiplier": 1}, {"up_to": null, "multiplier": 1.5}],
 "giant_deal": 3000000, "gross_margin": 0.75, "cash_collected": 0.5,
 "churned_share": 0.4, "clawback": true}
Tiers are marginal, as a share of quota; the last "up_to" is null (no cap). Optional "cap" limits commission.
cash_collected: share of sold value paid by the customer before commission is paid.
churned_share: share of sold value later lost; with clawback true that share of commission is recovered.
All shares 0 to 1. Run once per metric.
"""
import json
import math
import sys


def num(d, k, default=None, hi=None):
    v = d.get(k, default)
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0 or (hi is not None and v > hi):
        raise ValueError(f"{k} must be a number, 0 or more" + (f", at most {hi}" if hi is not None else ""))
    return v


def commission(d, sold):
    quota = num(d, "quota")
    if quota <= 0:
        raise ValueError("quota must be above 0")
    rate = num(d, "variable") / quota
    tiers = d.get("tiers") or [{"up_to": None, "multiplier": 1}]
    if tiers[-1].get("up_to") is not None:
        raise ValueError("last tier needs up_to null")
    pay, floor = 0.0, 0.0
    for i, t in enumerate(tiers):
        m = num(t, "multiplier")
        if t.get("up_to") is None:
            if i != len(tiers) - 1:
                raise ValueError("only the last tier may have up_to null")
            top = max(sold, floor)
        else:
            top = num(t, "up_to") * quota
            if top <= floor:
                raise ValueError("tiers must rise")
        pay += max(0.0, min(sold, top) - floor) * rate * m
        floor = top
    return min(pay, num(d, "cap")) if d.get("cap") is not None else pay


def simulate(d):
    if not isinstance(d, dict):
        raise ValueError("top level must be an object")
    base, variable, quota = num(d, "base"), num(d, "variable"), num(d, "quota")
    gm = num(d, "gross_margin", 1, hi=1)
    cash = num(d, "cash_collected", 1, hi=1)
    churn = num(d, "churned_share", 0, hi=1)
    cases = [("1%", 0.01 * quota), ("50%", 0.5 * quota), ("100%", quota), ("300%", 3 * quota)]
    if d.get("giant_deal") is not None:
        cases.append(("giant deal", num(d, "giant_deal")))
    rows = []
    for name, sold in cases:
        c = commission(d, sold)
        kept = c * (1 - churn) if d.get("clawback") else c
        flags = []
        if c > sold * cash:
            flags.append("commission exceeds cash collected")
        if kept > sold * (1 - churn) * gm:
            flags.append("commission exceeds gross profit that stays")
        if c > 5 * variable:
            flags.append("payout over 5x target variable (house rule): check windfall terms")
        rows.append({"case": name, "sold": round(sold, 2), "commission": round(c, 2), "pay_total": round(base + c, 2),
                     "commission_pct_of_sold": round(100 * c / sold, 2) if sold else None,
                     "commission_after_churn": round(kept, 2), "flags": flags})
    ote = base + variable
    return {"on_target_pay": ote, "quota_to_on_target_pay": round(quota / ote, 2) if ote else None, "cases": rows}


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            print(json.dumps(simulate(json.load(f)), indent=2))
    except (OSError, ValueError, AttributeError, TypeError) as e:
        sys.exit(f"Input error: {e}")
