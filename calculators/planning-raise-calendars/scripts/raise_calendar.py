#!/usr/bin/env python3
"""Zero-cash date, backward raise plan, US season flags, meeting volume. Standard library only.

Usage: python raise_calendar.py input.json
{"as_of": "2026-12-01", "cash": 900000, "net_burn_last_months": [70000, 80000, 75000, 75000],
 "checks_needed": 8, "conversion": 0.04, "minutes_per_conversation": 30, "meetings_per_week": 10}
net_burn_last_months: actual bank fall per month (3 to 6 months, use 4 when available). Negative = cash went up.
conversion: first conversations that become checks (1-4% reported by Techstars managers; use your own when you have it).
Season edges are approximate and US-only.
"""
import json
import math
import sys
from datetime import date, timedelta


def num(d, key, lo=0.0, hi=math.inf, default=None, open_lo=False):
    v = d.get(key, default)
    if v is None:
        raise ValueError(f"{key} is missing")
    v = float(v)
    if not math.isfinite(v) or v < lo or v > hi or (open_lo and v == lo):
        raise ValueError(f"{key} is out of range: {v}")
    return v


def back(d, months):
    y, m = divmod(d.year * 12 + d.month - 1 - months, 12)
    for day in (d.day, 30, 29, 28):
        try:
            return date(y, m + 1, min(day, d.day))
        except ValueError:
            continue


def nth_weekday(year, month, weekday, n):
    d = date(year, month, 1)
    return d + timedelta(days=(weekday - d.weekday()) % 7 + 7 * (n - 1))


def season(d):
    labor, thanks = nth_weekday(d.year, 9, 0, 1), nth_weekday(d.year, 11, 3, 4)
    if d >= thanks or d < date(d.year, 1, 5):
        return "nearly dead (holidays)"
    if d < date(d.year, 3, 11):
        return "hot"
    if d < date(d.year, 4, 10):
        return "not rated (spring break)"
    if d < date(d.year, 6, 11):
        return "slower"
    if d <= labor:
        return "thin, less competition"
    return "hot"


def run(d):
    start, cash = date.fromisoformat(d["as_of"]), num(d, "cash")
    burns = [float(x) for x in d["net_burn_last_months"]]
    if not 3 <= len(burns) <= 6 or not all(map(math.isfinite, burns)):
        raise ValueError("net_burn_last_months needs 3 to 6 numbers")
    checks, conv = num(d, "checks_needed", open_lo=True), num(d, "conversion", 0, 1, open_lo=True)
    calls = math.ceil(checks / conv - 1e-9)
    per_week = num(d, "meetings_per_week", open_lo=True, default=10)
    burn = sum(burns) / len(burns)
    out = {"average_net_burn": round(burn, 2), "conversations": calls,
           "meeting_hours": round(calls * num(d, "minutes_per_conversation", open_lo=True, default=30) / 60, 1),
           "weeks_of_meetings": math.ceil(calls / per_week - 1e-9)}
    if burn <= 0:
        out["zero_cash_date"] = None
        out["note"] = "Cash did not fall on average; no date is forced by cash."
        return out
    months = cash / burn
    zero = start + timedelta(days=int(months * 365.25 / 12))
    out["runway_months"] = round(months, 1)
    out["zero_cash_date"] = zero.isoformat()
    out["conservative_zero_cash_date"] = (start + timedelta(days=int(cash / max(burns) * 365.25 / 12))).isoformat()
    out["dates"] = {}
    for name, m in {"begin_broad_planning": 12, "begin_serious_preparation": 9, "latest_normal_raise_start": 6}.items():
        day = back(zero, m)
        out["dates"][name] = {"date": day.isoformat(), "passed": day < start, "us_season": season(max(day, start))}
    out["season_today"] = season(start)
    out["red_flag"] = months <= 6
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
