#!/usr/bin/env python3
"""Bottom-up sales capacity with ramp and attrition. Standard library only, no network.

Usage: python capacity.py plan.json
{"start": "2027-01", "months": 12, "target": 4000000,
 "annual_productivity": 800000, "sales_cycle_months": 4,
 "ramp_curve": [0, 0, 0.25, 0.5], "annual_attrition": 0.25, "span": 6,
 "reps": [{"name": "A", "start": "2026-01"}, {"name": "B", "start": "2027-04", "end": "2027-12"}]}
annual_productivity: observed new contract value per fully ramped rep.
ramp_curve: share of full output in months 1, 2, ... after joining; full output after that.
end: last month worked. annual_attrition: expected loss rate applied to reps with no "end",
from the later of plan start and their own start.
"""
import json
import math
import re
import sys


def month(s):
    if not isinstance(s, str) or not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", s):
        raise ValueError(f"bad month {s!r}, use YYYY-MM")
    return int(s[:4]) * 12 + int(s[5:]) - 1


def label(i):
    return f"{i // 12}-{i % 12 + 1:02d}"


def number(d, k, lo=0, hi=None):
    v = d.get(k)
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < lo or (hi is not None and v > hi):
        raise ValueError(f"{k} must be a number, at least {lo}" + (f", at most {hi}" if hi is not None else ""))
    return v


def plan(d):
    if not isinstance(d, dict):
        raise ValueError("top level must be an object")
    t0, n = month(d.get("start")), number(d, "months", 1, 60)
    if n != int(n):
        raise ValueError("months must be whole")
    n = int(n)
    target, prod = number(d, "target"), number(d, "annual_productivity")
    cycle = number(d, "sales_cycle_months")
    attr = number(d, "annual_attrition", 0, 0.99)
    span = number(d, "span", 1)
    curve, reps = d.get("ramp_curve"), d.get("reps")
    if not isinstance(curve, list) or any(isinstance(x, bool) or not isinstance(x, (int, float)) or not 0 <= x <= 1 for x in curve):
        raise ValueError("ramp_curve must be a list of numbers from 0 to 1")
    if not isinstance(reps, list) or not reps:
        raise ValueError("reps must be a non-empty list")
    rows, total, naive, peak = [], 0.0, 0.0, 0
    for m in range(t0, t0 + n):
        cap, heads, ramped = 0.0, 0, 0
        for r in reps:
            s = month(r.get("start"))
            e = month(r["end"]) if r.get("end") else None
            if e is not None and e < s:
                raise ValueError(f"{r.get('name')}: end before start")
            if m < s or (e is not None and m > e):
                continue
            k = m - s
            share = curve[k] if k < len(curve) else 1.0
            keep = 1.0 if e is not None else (1 - attr) ** ((m - max(s, t0)) / 12)
            heads += 1
            ramped += k >= len(curve)
            cap += share * keep * prod / 12
            naive += prod / 12
        total += cap
        peak = max(peak, heads)
        rows.append({"month": label(m), "reps": heads, "fully_ramped": ramped, "capacity": round(cap)})
    warn = []
    if len(curve) < cycle:
        warn.append("ramp is shorter than the sales cycle: lengthen it")
    if rows[-1]["reps"] and rows[-1]["fully_ramped"] / rows[-1]["reps"] < 0.6:
        warn.append("under 3 in 5 reps fully ramped at the end: managers will be stretched")
    return {"capacity": round(total), "target": target, "unsupported_gap": round(max(0, target - total)),
            "capacity_if_no_ramp_or_attrition": round(naive), "managers_at_peak": math.ceil(peak / span),
            "warnings": warn, "months": rows}


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            print(json.dumps(plan(json.load(f)), indent=2))
    except (OSError, ValueError, AttributeError, TypeError) as e:
        sys.exit(f"Input error: {e}")
