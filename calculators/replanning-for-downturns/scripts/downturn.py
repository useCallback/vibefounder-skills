#!/usr/bin/env python3
"""Valuation catch-up, burn multiple and Rule of 40. Standard library only.

Usage: python downturn.py input.json
{"last_valuation": 2000000000, "new_multiple": 15, "current_arr": 60000000, "cash": 80000000,
 "net_burn_period": 40000000, "net_new_arr_period": 10000000, "period_months": 12,
 "growth_rate": 0.5, "profit_margin": -0.3, "runway_to_keep_months": 12}
net_burn_period and net_new_arr_period cover the same past period. growth_rate is annual. Every block is optional.
new_multiple = the ARR multiple you assume after adding any growth or efficiency premium; it is a guess, so run several.
"""
import json
import math
import sys


def num(d, key, lo=0.0, hi=math.inf, default=None, open_lo=False):
    v = d.get(key, default)
    if v is None:
        raise ValueError(f"{key} is missing")
    v = float(v)
    if not math.isfinite(v) or v < lo or v > hi or (open_lo and v == lo):
        raise ValueError(f"{key} is out of range: {v}")
    return v


def run(d):
    out, burn = {}, None
    if "net_burn_period" in d:
        burn = num(d, "net_burn_period", -math.inf) / num(d, "period_months", open_lo=True)
        out["monthly_net_burn"] = round(burn, 2)
        if "net_new_arr_period" in d:
            new = num(d, "net_new_arr_period", -math.inf)
            out["burn_multiple"] = round(num(d, "net_burn_period", -math.inf) / new, 2) if new > 0 else None
            if new <= 0:
                out["burn_multiple_note"] = "net new ARR is zero or negative; the ratio has no meaning"
    if "growth_rate" in d:
        out["rule_of_40_pct"] = round(100 * (num(d, "growth_rate", -1) + num(d, "profit_margin", -math.inf)), 1)
    if "last_valuation" in d:
        target = num(d, "last_valuation", open_lo=True) / num(d, "new_multiple", open_lo=True)
        out["target_arr"] = round(target)
        if "current_arr" in d:
            arr = num(d, "current_arr", open_lo=True)
            out["arr_gap"] = round(max(0.0, target - arr))
            if burn is not None and burn > 0 and "cash" in d:
                months = num(d, "cash") / burn - num(d, "runway_to_keep_months", default=12)
                out["months_available"] = round(months, 1)
                if target > arr and months > 0:
                    out["required_monthly_growth"] = round((target / arr) ** (1 / months) - 1, 4)
                    out["required_burn_multiple_at_current_burn"] = round(burn * months / (target - arr), 2)
                elif target > arr:
                    out["note"] = "runway is already at or below the reserve; cut or fund before using this target"
    if not out:
        raise ValueError("no complete block of inputs given")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
