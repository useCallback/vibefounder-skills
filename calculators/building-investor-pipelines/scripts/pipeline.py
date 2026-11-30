#!/usr/bin/env python3
"""Rank investors, count only real money, flag stale next steps. Standard library only.

Usage: python pipeline.py input.json
{"as_of": "2026-12-01", "target": 1000000,
 "investors": [{"name": "A", "status": "talking", "p_yes": 0.2, "p_first": 0.1, "check": 250000,
                "leads": true, "valuation_sensitive": false, "conflict": false, "next_step_due": "2026-12-05"}]}
status: not_contacted, contacted, talking, verbal, written, signed, cash, passed.
p_yes = chance of any check; p_first = chance of being the first commitment. Both are guesses; keep them low.
Investors that do not lead get zero first-check value. Conflicts are excluded. Only status cash counts as banked.
"""
import json
import math
import sys
from datetime import date


def num(d, key, lo=0.0, hi=math.inf, default=None, open_lo=False):
    v = d.get(key, default)
    if v is None:
        raise ValueError(f"{key} is missing")
    v = float(v)
    if not math.isfinite(v) or v < lo or v > hi or (open_lo and v == lo):
        raise ValueError(f"{key} is out of range: {v}")
    return v


OPEN = ("not_contacted", "contacted", "talking", "verbal", "written", "signed")


def run(d):
    today, target = date.fromisoformat(d["as_of"]), num(d, "target", open_lo=True)
    rows, excluded, banked, promised, expected, stale = [], [], 0.0, 0.0, 0.0, []
    for r in d["investors"]:
        status = r.get("status", "not_contacted")
        if status not in OPEN + ("cash", "passed"):
            raise ValueError(f"unknown status {status} for {r.get('name')}")
        check = num(r, "check", open_lo=True)
        if status == "cash":
            banked += check
            continue
        if status == "passed" or r.get("conflict"):
            excluded.append(r["name"])
            continue
        if status in ("verbal", "written", "signed"):
            promised += check
        p, first = num(r, "p_yes", 0, 1), num(r, "p_first", 0, 1, 0)
        if first > p:
            raise ValueError(f"p_first cannot exceed p_yes for {r['name']}")
        ev = p * check
        expected += ev
        rows.append({"name": r["name"], "status": status, "expected_value": round(ev, 2),
                     "first_check_value": round(first * check, 2) if r.get("leads") else 0.0,
                     "valuation_sensitive": bool(r.get("valuation_sensitive"))})
        if status != "not_contacted":
            if not r.get("next_step_due"):
                stale.append({"name": r["name"], "problem": "no agreed next step"})
            elif date.fromisoformat(r["next_step_due"]) < today:
                stale.append({"name": r["name"], "problem": f"{(today - date.fromisoformat(r['next_step_due'])).days} days overdue"})
    rows.sort(key=lambda x: (x["valuation_sensitive"], -x["first_check_value"], -x["expected_value"], x["name"]))
    return {"banked": round(banked, 2), "promised_not_banked": round(promised, 2), "still_to_bank": round(max(0.0, target - banked), 2),
            "expected_from_open": round(expected, 2), "call_order": rows, "excluded": excluded, "stale": stale}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
