#!/usr/bin/env python3
"""Does the price support the way we sell? Standard library only.

Usage: python channel_fit.py --acv 900 --cac 1500 --margin 0.8 [--target 100000000] [--rep-comp 100000] [--comp-multiple 5]
acv = revenue per customer per YEAR. cac = full sales and marketing cost per new customer. margin = gross margin 0-1.
"""
import argparse
import math
import sys


def fit(acv, cac, margin, target=1e8, rep_comp=None, multiple=5):
    if acv <= 0 or cac < 0 or not 0 < margin <= 1 or target <= 0:
        raise ValueError("acv and target above 0, cac >= 0, margin above 0 and at most 1")
    if rep_comp is not None and (rep_comp <= 0 or multiple <= 0):
        raise ValueError("rep-comp and comp-multiple must be above 0")
    out = {"customers_for_target": math.ceil(target / acv - 1e-9), "payback_months": cac / (acv * margin / 12)}
    if rep_comp is not None:
        out["deals_per_rep_year"] = math.ceil(multiple * rep_comp / acv - 1e-9)
        out["deals_per_rep_month"] = multiple * rep_comp / acv / 12
    return out


def band(acv):
    """Kevin Hale's bands (YC, dated; he does not say what sits between 10k and 25k)."""
    if acv <= 2000:
        return "self-serve: inbound, same-day purchase, minimal support"
    if acv <= 10000:
        return "inside sales: demos, 1-3 month cycle"
    if acv <= 25000:
        return "between bands (no rule given): decide on measured payback"
    return "enterprise: 6-12 month cycle"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("acv", "cac", "margin"):
        p.add_argument("--" + k, type=float, required=True)
    p.add_argument("--target", type=float, default=1e8)
    p.add_argument("--rep-comp", type=float)
    p.add_argument("--comp-multiple", type=float, default=5)
    a = p.parse_args()
    try:
        r = fit(a.acv, a.cac, a.margin, a.target, a.rep_comp, a.comp_multiple)
    except ValueError as e:
        sys.exit(f"Input error: {e}")
    print(f"band: {band(a.acv)}")
    print(f"customers for {a.target:,.0f} per year: {r['customers_for_target']:,}")
    print(f"CAC payback on gross margin: {r['payback_months']:.1f} months (assumes nobody leaves before then)")
    if a.rep_comp:
        print(f"one rep must close {r['deals_per_rep_year']} deals a year ({r['deals_per_rep_month']:.1f} a month)")


if __name__ == "__main__":
    main()
