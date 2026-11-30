#!/usr/bin/env python3
"""Plain option scenarios for a candidate, before tax. Standard library only.

Usage: python equity_offer.py input.json
{"shares": 20000, "fully_diluted": 2000000, "strike": 0.5, "months": 48, "cliff_months": 12,
 "scenarios": [{"name": "flat", "equity_value": 10000000, "dilution": 0.2, "paid_before_common": 0}]}
equity_value: total company equity value at exit. dilution: share of the company given to NEW
holders between now and exit (0.2 = 20%). paid_before_common: money that leaves before common
holders share (preferences, debt); a simplification of real preference terms.
"""
import json
import math
import sys


def num(v, name, low=0.0):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < low:
        raise ValueError(f"{name} must be a number of at least {low}")
    return v


def run(d):
    shares, fd = num(d["shares"], "shares", 1), num(d["fully_diluted"], "fully_diluted", 1)
    strike = num(d["strike"], "strike")
    months, cliff = num(d.get("months", 48), "months", 1), num(d.get("cliff_months", 12), "cliff_months")
    if shares > fd or cliff > months:
        raise ValueError("shares cannot exceed fully_diluted, and cliff cannot exceed months")
    if not d.get("scenarios"):
        raise ValueError("scenarios must list at least one case")
    out = []
    for s in d["scenarios"]:
        dil = num(s.get("dilution", 0), "dilution")
        if dil >= 1:
            raise ValueError("dilution must be below 1; use 0.2 for 20%")
        value = num(s["equity_value"], "equity_value")
        common = max(0, value - num(s.get("paid_before_common", 0), "paid_before_common"))
        price = common * (1 - dil) / fd
        gain = max(price - strike, 0)
        years = {}
        for m in (12, 24, 36, 48):
            v = 0 if m < cliff else math.floor(shares * min(m, months) / months)
            years[f"month_{m}"] = {"vested_shares": v, "exercise_cost": round(v * strike, 2), "gain_before_tax": round(v * gain, 2)}
        out.append({"name": s["name"], "price_per_share": round(price, 4),
                    "ownership_after_dilution_pct": round(100 * shares / fd * (1 - dil), 4),
                    "worth_exercising": price > strike, "by_time_served": years})
    return {"ownership_now_pct": round(100 * shares / fd, 4), "full_exercise_cost": round(shares * strike, 2),
            "scenarios": out, "note": "Illustration, not a forecast. Before tax. Preferences simplified."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError, AttributeError) as e:
        sys.exit(f"Input error: {e!r}")
