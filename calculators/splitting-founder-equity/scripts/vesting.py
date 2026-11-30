#!/usr/bin/env python3
"""Vested and repurchasable founder shares at given leave dates. Standard library only.

Usage: python vesting.py input.json
{"grants": [{"holder": "A", "shares": 4000000, "price": "0.00001", "start": "2026-01-31",
             "months": 48, "cliff_months": 12, "leave_dates": ["2027-01-31"]}]}
months and cliff_months default to 48 and 12. Dates are YYYY-MM-DD.
Monthly vesting after the cliff, whole shares rounded down. An anniversary on a missing day
(Jan 31 + 1 month) falls on the last day of that month. Acceleration, transfers and
buyback deadlines are not modeled; the signed agreement controls.
"""
import calendar
import json
import sys
from datetime import date
from decimal import Decimal, InvalidOperation


def add_months(d, n):
    y, m = divmod(d.year * 12 + d.month - 1 + n, 12)
    return date(y, m + 1, min(d.day, calendar.monthrange(y, m + 1)[1]))


def months_served(start, end):
    n = (end.year - start.year) * 12 + end.month - start.month
    return n if add_months(start, n) <= end else n - 1


def whole(v, name, low=0):
    if isinstance(v, bool) or not isinstance(v, int) or v < low:
        raise ValueError(f"{name} must be a whole number of at least {low}")
    return v


def vested(shares, served, months=48, cliff=12):
    return 0 if served < cliff else shares * min(served, months) // months


def run(d):
    if not d.get("grants"):
        raise ValueError("grants must list at least one grant")
    out = []
    for g in d["grants"]:
        shares, months = whole(g["shares"], "shares", 1), whole(g.get("months", 48), "months", 1)
        cliff, price = whole(g.get("cliff_months", 12), "cliff_months"), Decimal(str(g["price"]))
        if cliff > months or not price.is_finite() or price < 0:
            raise ValueError("cliff_months cannot exceed months, and price must be 0 or more")
        start = date.fromisoformat(g["start"])
        rows = []
        for text in g["leave_dates"]:
            leave = date.fromisoformat(text)
            if leave < start:
                raise ValueError(f"leave date {text} is before the vesting start {start}")
            n = months_served(start, leave)
            v = vested(shares, n, months, cliff)
            rows.append({"leave_date": text, "months_served": n, "vested": v, "unvested": shares - v,
                         "vested_pct_of_grant": round(100 * v / shares, 2),
                         "repurchase_cost": str((shares - v) * price)})
        out.append({"holder": g["holder"], "shares": shares, "cliff_date": add_months(start, cliff).isoformat(),
                    "fully_vested": add_months(start, months).isoformat(), "departures": rows})
    return {"grants": out, "note": "No acceleration modeled. Not reviewed by a lawyer or CPA."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, InvalidOperation, OSError, AttributeError) as e:
        sys.exit(f"Input error: {e!r}")
