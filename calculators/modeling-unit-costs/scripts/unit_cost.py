#!/usr/bin/env python3
"""Unit cost sheet: gross margin, dominant lines, price needed, low-volume cash. Standard library only.

Usage: python unit_cost.py input.json
{"price": 250, "lines": [{"name": "reagents", "cost": 60}], "human_minutes": 20, "rework_rate": 0.1, "loaded_hourly": 60,
 "target_margin": 0.5, "fixed_monthly": 20000, "units": {"low": 50, "base": 200, "high": 500}, "cash": 100000}
Human cost = minutes x (1 + rework_rate) x hourly / 60. Give units, fixed_monthly and cash together, or none of them.
"""
import json
import sys


def sheet(d):
    if d["price"] <= 0 or d.get("rework_rate", 0) < 0 or not 0 <= d.get("target_margin", 0) < 1:
        raise ValueError("price above 0, rework_rate >= 0, target_margin 0 to below 1")
    lines = {}
    for x in d["lines"]:
        if x["cost"] < 0 or x["name"] in lines:
            raise ValueError(f"{x['name']}: cost must be >= 0 and names unique")
        lines[x["name"]] = x["cost"]
    if d.get("human_minutes"):
        lines["human time incl. rework"] = d["human_minutes"] * (1 + d.get("rework_rate", 0)) * d["loaded_hourly"] / 60
    total = sum(lines.values())
    if total <= 0:
        raise ValueError("total cost is zero; every step needs a measured cost or a quote")
    out = {"lines": sorted(lines.items(), key=lambda x: -x[1]), "total": total, "gross_profit": d["price"] - total,
           "gm": 1 - total / d["price"], "price_needed": total / (1 - d.get("target_margin", 0))}
    if "units" in d:
        out["months"] = {}
        for k, u in d["units"].items():
            net = u * out["gross_profit"] - d["fixed_monthly"]
            out["months"][k] = (net, None if net >= 0 else d["cash"] / -net * 365 / 12)
        out["breakeven_units"] = d["fixed_monthly"] / out["gross_profit"] if out["gross_profit"] > 0 else None
    return out


def main():
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            d = json.load(f)
        r = sheet(d)
    except (IndexError, OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}\n{__doc__}")
    print(f"unit cost {r['total']:,.2f}, gross profit {r['gross_profit']:,.2f}, gross margin {r['gm']:.0%}")
    for n, c in r["lines"]:
        print(f"  {n}: {c:,.2f} ({c / r['total']:.0%} of cost); cutting it 20% adds {0.2 * c / d['price']:.1%} of price to margin")
    if d.get("target_margin"):
        print(f"price needed for {d['target_margin']:.0%} margin at today's cost: {r['price_needed']:,.2f}")
    if "months" in r:
        for k, (net, days) in r["months"].items():
            print(f"{k} volume: {net:+,.0f} a month" + ("" if days is None else f", cash lasts {days:.0f} days"))
        b = r["breakeven_units"]
        print("breakeven units a month: " + ("none (each unit loses money)" if b is None else f"{b:.1f}"))


if __name__ == "__main__":
    main()
