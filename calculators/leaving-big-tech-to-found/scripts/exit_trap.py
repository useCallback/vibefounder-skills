#!/usr/bin/env python3
"""Golden-handcuffs check: unvested ratio, personal runway and equity forgone by leaving date. Standard library only.

Usage: python exit_trap.py input.json
{"savings": 120000, "monthly_take_home": 11000, "monthly_spend": 10000, "monthly_spend_after_leaving": 5500,
 "monthly_flexible_income": 1000, "vesting": [{"date": "2027-02-15", "amount": 45000}], "leave_dates": ["2027-01-31", "2027-03-01"]}
Amounts are after tax if possible, in one currency. A vest on the leaving date counts as received.
"""
import json
import sys
from datetime import date


def run(d):
    sav, take, spend, after = (float(d[k]) for k in ("savings", "monthly_take_home", "monthly_spend", "monthly_spend_after_leaving"))
    flex = float(d.get("monthly_flexible_income", 0))
    if min(sav, spend, after, flex) < 0 or take <= 0:
        raise ValueError("amounts cannot be negative and take-home must be above zero")
    vest = [(date.fromisoformat(v["date"]), float(v["amount"])) for v in d.get("vesting", [])]
    if any(a < 0 for _, a in vest):
        raise ValueError("vesting amounts cannot be negative")
    unv = sum(a for _, a in vest)
    ratio = unv / sav if sav else None
    net, spent = after - flex, spend / take
    out = [{"leave": s.isoformat(), "vested_by_then": round(sum(a for t, a in vest if t <= s), 2),
            "forgone": round(sum(a for t, a in vest if t > s), 2)} for s in sorted(date.fromisoformat(x) for x in d.get("leave_dates", []))]
    return {"unvested_total": unv, "unvested_to_savings": None if ratio is None else round(ratio, 2), "share_of_take_home_spent": round(spent, 2),
            "trap_sign": spent >= 1 and (ratio is None or ratio >= 2) and unv > 0,
            "personal_runway_months_today": None if net <= 0 else round(sav / net, 1),
            "runway_note": "flexible income covers spending" if net <= 0 else "savings / (spend after leaving - flexible income)", "by_leave_date": out}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except KeyError as e:
        sys.exit(f"error: missing {e}")
    except (OSError, ValueError, TypeError) as e:
        sys.exit(f"error: {e}")
