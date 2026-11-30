#!/usr/bin/env python3
"""Cash shock timeline and maturity ladder. Standard library only.

Usage: python cash_plan.py input.json
{
 "cash": 300000, "receipts": [90000, 90000, 90000, 90000, 90000, 90000], "costs": [100000, 100000, 100000, 100000, 100000, 100000],
 "shocks": [{"name": "top client 2 months late", "client_share": 0.4, "delay_months": 2},
            {"name": "top client lost", "client_share": 0.4, "lost_from_month": 2}],
 "ladder": {"cash": 5000000, "liquid_floor": 1000000, "tranche": 500000, "every_months": 3, "max_months": 24}
}
receipts and costs are monthly cash, same length. Balances are month-end; mid-month dips are not shown.
A delay moves the client's share of every month's receipts later. Receipts pushed past the last month are not counted.
Ladder: cash above the floor goes into equal tranches maturing every_months apart; anything beyond max_months stays liquid.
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


def timeline(cash, receipts, costs):
    bal, rows = cash, []
    for r, c in zip(receipts, costs):
        bal += r - c
        rows.append(round(bal, 2))
    neg = next((i + 1 for i, b in enumerate(rows) if b < 0), None)
    return {"month_end_balances": rows, "lowest": min([round(cash, 2)] + rows), "first_negative_month": neg}


def run(d):
    out = {}
    if "receipts" in d:
        cash, rec, cost = num(d, "cash"), [float(x) for x in d["receipts"]], [float(x) for x in d["costs"]]
        if len(rec) != len(cost) or not rec or any(not math.isfinite(x) or x < 0 for x in rec + cost):
            raise ValueError("receipts and costs need the same length and no negative values")
        out["base"], out["shocks"] = timeline(cash, rec, cost), {}
        for s in d.get("shocks", []):
            share = num(s, "client_share", 0, 1)
            if "lost_from_month" in s:
                k = int(num(s, "lost_from_month", 1))
                new = [r * (1 - share) if i + 1 >= k else r for i, r in enumerate(rec)]
            else:
                k = int(num(s, "delay_months", 1))
                new = [r * (1 - share) + (rec[i - k] * share if i >= k else 0.0) for i, r in enumerate(rec)]
            out["shocks"][s["name"]] = timeline(cash, new, cost)
    if "ladder" in d:
        x = d["ladder"]
        cash, floor, size = num(x, "cash"), num(x, "liquid_floor"), num(x, "tranche", open_lo=True)
        step, limit = int(num(x, "every_months", 1)), num(x, "max_months", 1)
        if cash < floor:
            raise ValueError("cash is below the liquid floor; there is nothing to ladder")
        left, month, rungs = cash - floor, step, []
        while left > 0.005 and month <= limit:
            amt = min(size, left)
            rungs.append({"matures_in_months": month, "amount": round(amt, 2)})
            left -= amt
            month += step
        out["ladder"] = {"kept_liquid": round(floor + left, 2), "tranches": rungs}
    if not out:
        raise ValueError("give receipts/costs or ladder")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
