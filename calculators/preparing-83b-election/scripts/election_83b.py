#!/usr/bin/env python3
"""83(b) deadline and Form 15620 boxes 6-8 arithmetic. Standard library only. Not tax advice.

Usage: python election_83b.py input.json
{"transfer_date": "2026-11-20", "quantity": 4000000, "fmv_per_share": "0.00001", "price_per_share": "0.00001",
 "today": "2026-11-30"}        "today" is optional; amounts are strings to keep decimals exact.
Rules: Form 15620 instructions (Rev. 4-2025), https://www.irs.gov/pub/irs-pdf/f15620.pdf, and
https://www.law.cornell.edu/cfr/text/26/1.83-2 (checked 2026-11-30).
"""
import json
import sys
from datetime import date, timedelta
from decimal import Decimal as D, InvalidOperation


def calculate(d):
    transfer = date.fromisoformat(d["transfer_date"])
    today = date.fromisoformat(d["today"]) if d.get("today") else date.today()
    day30 = transfer + timedelta(days=30)
    rolled = day30
    while rolled.weekday() > 4:
        rolled += timedelta(days=1)
    qty, fmv, price = D(str(d["quantity"])), D(str(d["fmv_per_share"])), D(str(d["price_per_share"]))
    if qty <= 0 or fmv < 0 or price < 0:
        raise ValueError("quantity must be above zero; prices cannot be negative")
    box6c, box7c = qty * fmv, qty * price
    left = (day30 - today).days
    if today > rolled:
        status = "PAST THE DATE CALCULATED HERE: take to counsel today; a legal holiday may matter"
    elif left < 0:
        status = "ONLY THE WEEKEND ROLL MAY REMAIN: take to counsel now"
    else:
        status = f"{left} days left"
    return {"plan_for_day_30": day30.isoformat(), "weekend_rolled_postmark_date": rolled.isoformat(),
            "legal_holidays_checked": False, "days_left": left, "status": status,
            "box_6c_total_fmv": f"{box6c:f}", "box_7c_total_paid": f"{box7c:f}", "box_8_income": f"{box6c - box7c:f}",
            "check_fmv": "price above FMV: recheck both values" if price > fmv else None}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(calculate(json.load(f)), indent=2))
    except (OSError, KeyError, ValueError, TypeError, InvalidOperation) as e:
        sys.exit(f"Input error: {e!r}")
