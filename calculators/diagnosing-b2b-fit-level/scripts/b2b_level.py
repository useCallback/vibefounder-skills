#!/usr/bin/env python3
"""Place a sales-led B2B startup on First Round's four fit levels and compute efficiency metrics.

Usage: python b2b_level.py input.json
{"customers": 12, "arr": 900000, "months_at_level": 14,
 "net_burn": 600000, "net_new_arr": 300000,
 "quarter_revenue": 225000, "prior_quarter_revenue": 180000, "prior_quarter_sales_marketing": 240000,
 "start_arr": 600000, "expansion": 90000, "contraction": 20000, "churned": 40000, "gross_margin": 0.62}
Only customers and arr are required. net_burn and net_new_arr must cover the same period; the ARR movement
fields must cover one same cohort and year. Thresholds are one investor's, as stated on video: verify before use.
When customers and ARR point to different levels, the lower one is used (house rule).
"""
import json
import sys

NAMES = {0: "below L1", 1: "L1 nascent", 2: "L2 developing", 3: "L3 strong", 4: "L4 extreme"}
STUCK = {1: (6, 12), 2: (12, 18)}
BENCH = {2: {"magic_number": (">=", 0.5), "nrr_pct": (">=", 100), "gross_margin_pct": (">=", 50), "burn_multiple": ("<=", 5)},
         3: {"nrr_pct": (">", 110), "gross_margin_pct": (">", 60), "burn_multiple": ("<=", 3)},
         4: {"magic_number": (">", 1), "nrr_pct": (">", 120), "gross_margin_pct": (">", 80), "burn_multiple": ("<", 1)}}
OPS = {">=": lambda a, b: a >= b, ">": lambda a, b: a > b, "<=": lambda a, b: a <= b, "<": lambda a, b: a < b}


def levels(customers, arr):
    c = 0 if customers < 3 else 1 if customers < 5 else 2 if customers < 25 else 3 if customers < 100 else 4
    a = 1 if arr < 500_000 else 2 if arr < 5_000_000 else 3 if arr <= 25_000_000 else 4
    return c, a


def run(d):
    for k, v in d.items():
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise ValueError(f"{k} must be a number")
    if d["customers"] < 0 or d["arr"] < 0:
        raise ValueError("customers and arr cannot be negative")
    c, a = levels(d["customers"], d["arr"])
    lv = min(c, a)
    out = {"level": NAMES[lv], "by_customers": NAMES[c], "by_arr": NAMES[a], "signals_agree": c == a, "metrics": {}, "checks": {}, "notes": []}
    m, notes = out["metrics"], out["notes"]
    if "net_burn" in d and "net_new_arr" in d:
        if d["net_new_arr"] > 0:
            m["burn_multiple"] = round(d["net_burn"] / d["net_new_arr"], 2)
        else:
            notes.append("net new ARR is zero or negative: no meaningful burn multiple; worse than any threshold")
    if {"quarter_revenue", "prior_quarter_revenue", "prior_quarter_sales_marketing"} <= d.keys():
        if d["prior_quarter_sales_marketing"] <= 0:
            raise ValueError("prior_quarter_sales_marketing must be above zero")
        m["magic_number"] = round((d["quarter_revenue"] - d["prior_quarter_revenue"]) * 4 / d["prior_quarter_sales_marketing"], 2)
    if "start_arr" in d:
        if d["start_arr"] <= 0:
            raise ValueError("start_arr must be above zero")
        m["nrr_pct"] = round(100 * (d["start_arr"] + d.get("expansion", 0) - d.get("contraction", 0) - d.get("churned", 0)) / d["start_arr"], 1)
    if "gross_margin" in d:
        if d["gross_margin"] > 1:
            raise ValueError("gross_margin is a share, for example 0.62")
        m["gross_margin_pct"] = round(100 * d["gross_margin"], 1)
    for k, (op, t) in BENCH.get(lv, {}).items():
        out["checks"][k] = f"{'meets' if OPS[op](m[k], t) else 'misses'} {op} {t}" if k in m else "not given"
    if "months_at_level" in d and lv in STUCK:
        lo, hi = STUCK[lv]
        mo = d["months_at_level"]
        out["stuck"] = "past the stuck range" if mo > hi else "inside the stuck range" if mo >= lo else "not yet"
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except KeyError as e:
        sys.exit(f"error: missing {e}")
    except (OSError, ValueError) as e:
        sys.exit(f"error: {e}")
