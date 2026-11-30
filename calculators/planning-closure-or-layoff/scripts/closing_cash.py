"""Dated cash ledger for a closure or layoff, plus the last day before the reserve is touched.

Usage: python closing_cash.py input.json
{"as_of": "2026-11-30", "cash": 200000, "restricted_cash": 0, "monthly_net_burn": 60000,
 "items": [{"name": "Final wages", "date": "2026-12-31", "amount": -50000},
           {"name": "Customer pays", "date": "2026-12-15", "amount": 10000, "certain": false}]}
Negative = money out. Inflows need "certain": true to be counted. Same-day outflows go first.
monthly_net_burn is optional and used ONLY for the last-day estimate (30-day months). That
estimate assumes every listed outflow is a closing cost still due in full after waiting,
so leave normal running costs out of items when you use it.
Arithmetic only. Legal priority, trust money and filing duties are not modelled.
"""
import json
import math
import sys
from datetime import date, timedelta


def ledger(data):
    try:
        as_of = date.fromisoformat(data["as_of"])
        cash = float(data["cash"]) - float(data.get("restricted_cash", 0))
    except (KeyError, TypeError, ValueError):
        raise ValueError("need as_of (YYYY-MM-DD) and cash as a number")
    items, ignored = [], []
    for i in data.get("items") or []:
        try:
            d, a = date.fromisoformat(i["date"]), float(i["amount"])
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"bad item {i}")
        if d < as_of:
            raise ValueError(f"{i.get('name')}: date is before as_of; reflect it in cash, or date unpaid items as_of")
        if a > 0 and i.get("certain") is not True:
            ignored.append(i.get("name"))
            continue
        items.append((d, a > 0, i.get("name"), a))
    if not items:
        raise ValueError("no countable items")
    items.sort(key=lambda x: (x[0], x[1]))
    bal, low, first, rows = cash, cash, None, []
    for d, _, n, a in items:
        bal += a
        rows.append([d.isoformat(), n, a, round(bal, 2)])
        low = min(low, bal)
        if bal < 0 and first is None:
            first = d.isoformat()
    reserve = sum(-a for _, inflow, _, a in items if not inflow)
    res = {"usable_cash": round(cash, 2), "reserve_needed": round(reserve, 2), "ledger": rows,
           "closing_cash": round(bal, 2), "lowest_cash": round(low, 2), "first_shortfall": first,
           "uncertain_inflows_ignored": ignored}
    b = data.get("monthly_net_burn")
    if b is not None:
        if not isinstance(b, (int, float)) or b <= 0:
            raise ValueError("monthly_net_burn must be > 0")
        spare = cash - reserve
        res["last_day_before_reserve_is_touched"] = (
            (as_of + timedelta(days=math.floor(spare * 30 / b))).isoformat() if spare >= 0 else "already passed")
    return res


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as fh:
            print(json.dumps(ledger(json.load(fh)), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
