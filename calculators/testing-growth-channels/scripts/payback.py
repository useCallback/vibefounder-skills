#!/usr/bin/env python3
"""CAC, payback and cash exposure by channel or segment. Standard library only.

Usage: python payback.py input.json
{"segments": [{"name": "search", "spend": 2000, "customers": 10, "net_receipts": [100, 50, 50], "buy_per_month": 10}]}
spend = everything spent on the channel, including wages. customers = new paying customers from it.
net_receipts = cash per ACQUIRED customer in month 1, 2, ... after variable cost, refunds and people who left.
buy_per_month (optional) = customers you would buy every month; shows cash needed over the receipt months.
"""
import json
import sys


def analyze(s):
    if s["spend"] < 0 or s["customers"] < 0 or not s["net_receipts"]:
        raise ValueError(f"{s['name']}: spend and customers must be >= 0 and net_receipts not empty")
    if s["customers"] == 0:
        return {"name": s["name"], "cac": None, "spend": s["spend"]}
    cac, cum, payback, holes = s["spend"] / s["customers"], 0.0, None, []
    for m, r in enumerate(s["net_receipts"], 1):
        cum += r
        holes.append(cum - cac)
        if payback is None and cum >= cac - 1e-9:
            payback = m
    out = {"name": s["name"], "cac": cac, "payback_month": payback, "value_observed": cum, "ratio": cum / cac if cac else None,
           "net_by_month": holes, "months": len(holes)}
    n = s.get("buy_per_month")
    if n:
        cash = low = 0.0
        for m in range(len(holes)):  # pay CAC at the start of each month; receipts arrive by its end
            cash -= n * cac
            low = min(low, cash)
            cash += n * sum(s["net_receipts"][: m + 1])
            low = min(low, cash)
        out["program_low"], out["program_end"] = low, cash
    return out


def band(payback, months):
    """Limits given by Adora Cheung (YC lecture, 2014): 3 months safe, 12 for risk lovers, beyond that unsafe."""
    if payback is None:
        return f"not paid back within the {months} months observed"
    return "within 3 months: safe by this rule" if payback <= 3 else "4-12 months: risky" if payback <= 12 else "over 12 months: unsafe"


def main():
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            rows = [analyze(s) for s in json.load(f)["segments"]]
    except (IndexError, OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}\n{__doc__}")
    for r in rows:
        if r["cac"] is None:
            print(f"{r['name']}: {r['spend']:,.0f} spent, no customers yet. CAC is undefined, not zero.")
            continue
        print(f"{r['name']}: CAC {r['cac']:,.2f}; payback month {r['payback_month'] or 'none'} ({band(r['payback_month'], r['months'])})")
        print(f"  observed value {r['value_observed']:,.2f} over {r['months']} months; after month 1: {r['net_by_month'][0]:+,.2f} per customer")
        if "program_low" in r:
            print(f"  buying every month: lowest cash {r['program_low']:,.0f}, after {r['months']} months {r['program_end']:+,.0f}")


if __name__ == "__main__":
    main()
