#!/usr/bin/env python3
"""Delaware franchise tax for a domestic stock corporation, both methods. Standard library only.

Usage: python franchise_tax.py input.json
Input: {"classes": [{"authorized": 10000000, "par": 0.00001}], "issued": 8000000, "gross_assets": 100000}
"par": null or 0 means no-par stock.
Rules: https://corp.delaware.gov/frtaxcalc/ and /paytaxes/ (checked 2026-11-30).
"""
import json
import sys
from datetime import date
from decimal import ROUND_CEILING, ROUND_HALF_UP, Decimal as D

RULES_CHECKED = date(2026, 11, 30)
RULES_EXPIRE = date(2027, 6, 30)
CENT, MILLION = D("0.01"), D(1000000)
MAX_TAX, REPORT_FEE = D(200000), D(50)


def authorized_method(total):
    if total <= 5000:
        return D(175)
    if total <= 10000:
        return D(250)
    extra = (D(total - 10000) / 10000).to_integral_value(ROUND_CEILING)
    return min(D(250) + extra * 85, MAX_TAX)


def assumed_par_method(classes, issued, gross):
    assumed = (D(gross) / D(issued)).quantize(D("0.000001"), ROUND_HALF_UP)
    capital = sum((D(c["authorized"]) * max(D(str(c["par"])), assumed) for c in classes), D(0))
    if capital >= MILLION:
        units = (capital / MILLION).to_integral_value(ROUND_CEILING)
    else:
        units = capital / MILLION
    tax = (units * 400).quantize(CENT, ROUND_HALF_UP)
    return assumed, capital, min(max(tax, D(400)), MAX_TAX)


def calculate(data):
    classes = data["classes"]
    issued = data.get("issued")
    gross = data.get("gross_assets")
    if not classes or any(int(c["authorized"]) <= 0 for c in classes):
        raise ValueError("each class needs authorized shares above zero")
    total = sum(int(c["authorized"]) for c in classes)
    out = {"authorized_shares_total": total, "authorized_shares_tax": authorized_method(total)}
    no_par = any(not c.get("par") for c in classes)
    if no_par:
        out["assumed_par_tax"] = None
        out["note"] = "No-par stock present: this tool reports only the Authorized Shares method. Confirm mixed par/no-par cases with the state."
    elif not issued or gross is None:
        out["assumed_par_tax"] = None
        out["note"] = "Issued shares and total gross assets are required for the Assumed Par Value Capital method."
    else:
        if int(issued) > total:
            raise ValueError("issued shares exceed authorized shares")
        if D(str(gross)) < 0:
            raise ValueError("gross assets cannot be negative")
        assumed, capital, tax = assumed_par_method(classes, int(issued), str(gross))
        out.update(assumed_par=assumed, assumed_par_capital=capital.quantize(CENT), assumed_par_tax=tax)
    options = [x for x in (out["authorized_shares_tax"], out["assumed_par_tax"]) if x is not None]
    out["lower_tax"] = min(options)
    out["both_methods_compared"] = len(options) == 2
    out["annual_report_fee"] = REPORT_FEE
    out["total_with_report"] = out["lower_tax"] + REPORT_FEE
    out["estimated_payments_may_apply"] = out["lower_tax"] >= 5000
    out["rules_checked"] = RULES_CHECKED.isoformat()
    out["rules_stale"] = date.today() > RULES_EXPIRE
    return out


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            result = calculate(json.load(f))
    except (KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}")
    print(json.dumps(result, indent=2, default=lambda x: float(x)))
    if result["rules_stale"]:
        print("WARNING: rules are past their review date. Verify at https://corp.delaware.gov/frtaxcalc/", file=sys.stderr)


if __name__ == "__main__":
    main()
