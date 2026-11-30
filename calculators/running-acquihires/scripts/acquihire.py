#!/usr/bin/env python3
"""Acquihire closing cash and shareholder waterfall. Standard library only.

Usage: python acquihire.py input.json
{"price_per_person": 200000, "accepted": 8, "maximum_price": 2000000, "minimum_accepted": 6,
 "debts": {"note": 100000}, "wind_down": 50000, "deferred_fraction": 0.0,
 "holders": {"Founders": 8000000, "Investors (as converted)": 2000000},
 "retention_pool": 1000000, "retention_years": 4}
debts are paid in full before shareholders. holders get the rest by share; use waterfall.py (explaining-term-sheets) if
preferred stock has a preference. Retention pay is separate from the price.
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
    people, floor = int(num(d, "accepted")), int(num(d, "minimum_accepted", default=0))
    price = num(d, "price_per_person") * people
    if d.get("maximum_price") is not None:
        price = min(price, num(d, "maximum_price"))
    deferred = price * num(d, "deferred_fraction", 0, 1, 0)
    claims = sum(num({"debt": v}, "debt") for v in d.get("debts", {}).values()) + num(d, "wind_down", default=0)
    closing = price - deferred
    to_holders = closing - claims
    holders = {k: float(v) for k, v in d.get("holders", {}).items()}
    if any(not math.isfinite(v) or v <= 0 for v in holders.values()):
        raise ValueError("holders need positive shares")
    total = sum(holders.values())
    out = {"condition_met": people >= floor, "price": round(price, 2), "deferred": round(deferred, 2),
           "cash_at_closing": round(closing, 2), "debts_and_wind_down": round(claims, 2),
           "shortfall_on_claims": round(max(0.0, -to_holders), 2), "left_for_shareholders_at_closing": round(max(0.0, to_holders), 2)}
    if total:
        out["shareholders"] = {k: round(max(0.0, to_holders) * v / total, 2) for k, v in holders.items()}
    if d.get("retention_pool"):
        out["retention_per_year"] = round(num(d, "retention_pool") / num(d, "retention_years", open_lo=True), 2)
        out["total_cost_to_buyer"] = round(price + num(d, "retention_pool"), 2)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
