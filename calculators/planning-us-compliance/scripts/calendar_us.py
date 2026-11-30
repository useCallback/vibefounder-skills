#!/usr/bin/env python3
"""Baseline dates for a Delaware C corporation. Standard library only. Not a complete compliance list.

Usage: python calendar_us.py input.json
{"tax_year_end": "2026-12-31", "stock_transfer_dates": {"Founder A": "2026-11-20"}, "stock_subject_to_vesting": true,
 "foreign_person_owns_25pct": "yes|no|unknown", "related_party_transactions": "yes|no|unknown", "formed_in_us": true}
Rules checked 2026-11-30 against IRS, FinCEN and Delaware pages listed in references/sources.md.
"""
import json
import sys
from datetime import date, timedelta

EXPIRES = date(2027, 6, 30)


def form_1120_due(end):
    months = 3 if (end.month == 6) else 4          # June year-ends use the 15th day of the 3rd month
    y, m = divmod(end.month - 1 + months, 12)
    return date(end.year + y, m + 1, 15)


def roll(d):
    """Next weekday. Legal holidays are NOT handled."""
    while d.weekday() > 4:
        d += timedelta(days=1)
    return d


def build(d):
    end = date.fromisoformat(d["tax_year_end"])
    items = []
    if d.get("stock_subject_to_vesting"):
        for who, t in d.get("stock_transfer_dates", {}).items():
            last = date.fromisoformat(t) + timedelta(days=30)
            items.append({"date": last.isoformat(), "item": f"83(b) outer limit: {who}", "status": "DECIDE WITH ADVISER NOW",
                          "note": "30 days after transfer. Cannot be fixed later. Aim for the first week; keep proof of filing."})
    items.append({"date": date(end.year + 1, 3, 1).isoformat(), "item": f"Delaware annual report and franchise tax for {end.year}",
                  "status": "REQUIRED", "note": "Assumes the corporation existed in that calendar year. Late: $200 plus 1.5% per month."})
    due = roll(form_1120_due(end))
    items.append({"date": due.isoformat(), "item": "Form 1120 (or Form 7004 to extend filing time)", "status": "REQUIRED",
                  "note": "Holidays not checked. An extension to file is generally not an extension to pay."})
    own, tx = d.get("foreign_person_owns_25pct", "unknown"), d.get("related_party_transactions", "unknown")
    if own == "no":
        s, n = "LIKELY NOT TRIGGERED", "Confirm direct, indirect and constructive ownership (section 318 rules)."
    elif own == "yes" and tx == "yes":
        s, n = "LIKELY REQUIRED", "Attach to Form 1120. Penalty for failure: $25,000. Confirm transaction types with a CPA."
    elif own == "yes" and tx == "no":
        s, n = "LIKELY NOT REQUIRED", "Required only if there was a reportable transaction. Recheck loans, reimbursements, services, property, free use of assets."
    else:
        s, n = "UNKNOWN", "Ask: did any one foreign person own 25%+ at any time, and was there any transaction with a related party?"
    items.append({"date": due.isoformat(), "item": "Form 5472", "status": s, "note": n})
    items.append({"date": None, "item": "FinCEN beneficial ownership report",
                  "status": "EXEMPT (formed in US)" if d.get("formed_in_us", True) else "CHECK: foreign entity registered in a state may report",
                  "note": "Final rule effective 2026-08-14."})
    items.sort(key=lambda x: (x["date"] is None, x["date"] or ""))
    return {"items": items, "rules_stale": date.today() > EXPIRES,
            "not_covered": ["home-country tax", "other US states", "payroll", "1099/1042", "sales tax", "immigration", "licences", "estimated tax"]}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(build(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}")
