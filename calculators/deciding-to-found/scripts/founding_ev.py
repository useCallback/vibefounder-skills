#!/usr/bin/env python3
"""Compare the expected money from founding and from joining. Standard library only. Pre-tax, undiscounted.

Usage: python founding_ev.py input.json
{"years": 5,
 "found": {"salary": 60000, "outcomes": [{"label": "sale", "exit": 100000000, "stake": 0.10, "preferences": 0, "p": 0.02}]},
 "join":  {"salary": 200000, "outcomes": [{"label": "ipo", "exit": 20000000000, "stake": 0.0005, "cost": 0, "p": 0.1}]}}
stake is the share at exit AFTER dilution. payout = max(0, (exit - preferences) x stake - cost); cost is option exercise cost.
Set preferences to 0 in outcomes where investors would convert to common. Probability left over pays zero.
"""
import json
import sys


def side(s, years, name):
    total_p, ev = 0.0, 0.0
    for o in s["outcomes"]:
        p, st = o["p"], o["stake"]
        if not 0 <= p <= 1 or not 0 <= st <= 1 or min(o["exit"], o.get("preferences", 0), o.get("cost", 0)) < 0:
            raise ValueError(f"{name}: p and stake must be 0-1; money cannot be negative")
        total_p += p
        ev += p * max(0.0, max(0.0, o["exit"] - o.get("preferences", 0)) * st - o.get("cost", 0))
    if total_p > 1 + 1e-9:
        raise ValueError(f"{name}: probabilities add to {total_p:.3f}, above 1")
    pay = s.get("salary", 0) * years
    return {"p": total_p, "equity_ev": ev, "salary_total": pay, "ev": ev + pay}


def run(d):
    if d["years"] <= 0:
        raise ValueError("years must be above zero")
    f, j = side(d["found"], d["years"], "found"), side(d["join"], d["years"], "join")
    avg = f["equity_ev"] / f["p"] if f["p"] else 0
    need = (j["ev"] - f["salary_total"]) / avg if avg else None
    grid = {f"found x{a}, join x{b}": round(f["equity_ev"] * a + f["salary_total"] - j["equity_ev"] * b - j["salary_total"])
            for a in (0.5, 1, 2) for b in (0.5, 1, 2) if f["p"] * a <= 1 and j["p"] * b <= 1}
    return {"found": {k: round(v, 4) for k, v in f.items()}, "join": {k: round(v, 4) for k, v in j.items()},
            "found_minus_join": round(f["ev"] - j["ev"]),
            "chance_of_no_listed_outcome": {"found": round(1 - f["p"], 4), "join": round(1 - j["p"], 4)},
            "break_even_p_found": None if need is None else round(max(0, need), 4),
            "break_even_reachable": need is not None and need <= 1,
            "found_minus_join_when_probabilities_scale": grid}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as fh:
            print(json.dumps(run(json.load(fh)), indent=2))
    except KeyError as e:
        sys.exit(f"error: missing {e}")
    except (OSError, ValueError, TypeError) as e:
        sys.exit(f"error: {e}")
