#!/usr/bin/env python3
"""Fund-fit and bottom-up market arithmetic. Standard library only.

Usage: python venture_fit.py input.json
{
 "market": {"customers": 40000, "share": 0.10, "uses_per_year": 12, "revenue_per_use": 500, "gross_margin": 0.8},
 "funds": [{"name": "Fund A", "fund_size": 100000000, "check": 5000000, "post_money": 100000000,
            "ownership_at_exit": 0.10, "band": [0.10, 0.30]}],
 "target_multiple": 10,
 "payoff": {"exit": 1000000000, "ownership": 0.2, "carry": 0.2, "partners": 5}
}
All blocks are optional. ownership_at_exit is after later dilution. Omit it to use the bought ownership
multiplied by "retained" (default 0.6, a house assumption). band is the fund's own stated range, if known.
Not modeled: preferences, taxes, recycling, fees, time value.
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
    out = {}
    if "market" in d:
        m = d["market"]
        rev = num(m, "customers") * num(m, "share", 0, 1) * num(m, "uses_per_year") * num(m, "revenue_per_use")
        gp = rev * num(m, "gross_margin", 0, 1, 1)
        out["market"] = {"annual_revenue": round(rev, 2), "annual_gross_profit": round(gp, 2),
                         "passes_100m_gross_profit_screen": gp >= 1e8}
    if "funds" in d:
        out["funds"] = []
        for f in d["funds"]:
            post = num(f, "post_money", open_lo=True)
            own = num(f, "check", open_lo=True) / post
            if own >= 1:
                raise ValueError(f"check must be below post_money for {f.get('name')}")
            at_exit = num(f, "ownership_at_exit", 0, 1, own * num(f, "retained", 0, 1, 0.6), open_lo=True)
            note = None
            if at_exit > own:
                note = "ownership_at_exit exceeds what this check buys; needs follow-on money or an earlier holding"
            row = {"name": f.get("name"), "ownership_bought_pct": round(own * 100, 2),
                   "required_exit_to_return_fund": round(num(f, "fund_size", open_lo=True) / at_exit), "note": note}
            if f.get("band"):
                lo, hi = map(float, f["band"])
                if not 0 <= lo <= hi <= 1:
                    raise ValueError("band must be two fractions, low then high")
                row["inside_band"] = lo - 1e-12 <= own <= hi + 1e-12
            if d.get("target_multiple"):
                row["value_needed_for_target_multiple_before_dilution"] = round(post * num(d, "target_multiple", open_lo=True))
            out["funds"].append(row)
    if "payoff" in d:
        p = d["payoff"]
        out["partner_payoff_before_tax_and_dilution"] = round(
            num(p, "exit") * num(p, "ownership", 0, 1) * num(p, "carry", 0, 1) / num(p, "partners", open_lo=True), 2)
    if not out:
        raise ValueError("give at least one of: market, funds, payoff")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
