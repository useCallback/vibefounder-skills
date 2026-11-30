#!/usr/bin/env python3
"""Compare sales with thresholds YOU verified. Contains no tax thresholds. Standard library only.

Usage: python nexus_monitor.py sales.csv rules.json
sales.csv columns: date,jurisdiction,amount,marketplace (yes/no). One row per transaction; refunds are negative.
rules.json: {"as_of": "2026-11-30", "rules": [{"jurisdiction": "TX", "amount": 500000, "count": null,
  "logic": "amount|count|or|and", "comparison": "over|at_least", "window": "rolling_12m|current_year|previous_year",
  "include_marketplace": false, "verified_on": "2026-11-30", "source": "https://official-page"}]}
"""
import csv
import json
import sys
from datetime import date, timedelta
from decimal import Decimal as D, InvalidOperation


def window(name, as_of):
    if name == "current_year":
        return date(as_of.year, 1, 1), as_of
    if name == "previous_year":
        return date(as_of.year - 1, 1, 1), date(as_of.year - 1, 12, 31)
    if name == "rolling_12m":
        day = 28 if (as_of.month, as_of.day) == (2, 29) else as_of.day
        return date(as_of.year - 1, as_of.month, day) + timedelta(days=1), as_of
    raise ValueError(f"unknown window {name}")


def check(rows, cfg):
    as_of, out = date.fromisoformat(cfg["as_of"]), []
    for r in cfg["rules"]:
        where, logic = r["jurisdiction"], r["logic"]
        if logic not in ("amount", "count", "or", "and") or r["comparison"] not in ("over", "at_least"):
            raise ValueError(f"{where}: bad logic or comparison")
        if (logic != "count" and r.get("amount") is None) or (logic != "amount" and r.get("count") is None):
            raise ValueError(f"{where}: logic needs a threshold that is missing")
        lo, hi = window(r["window"], as_of)
        amount, count = D(0), 0
        for s in rows:
            if s["jurisdiction"] != where or not lo <= date.fromisoformat(s["date"]) <= hi:
                continue
            market = s["marketplace"].strip().lower()
            if market not in ("yes", "no"):
                raise ValueError("marketplace must be yes or no on every row")
            if market == "yes" and not r["include_marketplace"]:
                continue
            v = D(s["amount"])
            amount += v
            count += v > 0
        over = r["comparison"] == "over"
        a = r.get("amount") is not None and (amount > D(str(r["amount"])) if over else amount >= D(str(r["amount"])))
        c = r.get("count") is not None and (count > r["count"] if over else count >= r["count"])
        hit = {"amount": a, "count": c, "or": a or c, "and": a and c}[logic]
        out.append({"jurisdiction": where, "window": [lo.isoformat(), hi.isoformat()], "sales": str(amount),
                    "transactions": count, "crossed": hit,
                    "status": "ok" if r.get("verified_on") and r.get("source") else "UNVERIFIED RULE"})
    known = {r["jurisdiction"] for r in cfg["rules"]}
    return {"results": out, "no_rule_for": sorted({s["jurisdiction"] for s in rows} - known),
            "not_checked": ["physical presence", "taxability", "customer type", "home-rule cities"]}


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], newline="", encoding="utf-8-sig") as f, open(sys.argv[2], encoding="utf-8") as g:
            print(json.dumps(check(list(csv.DictReader(f)), json.load(g)), indent=2))
    except (OSError, KeyError, ValueError, TypeError, AttributeError, InvalidOperation) as e:
        sys.exit(f"Input error: {e!r}")
