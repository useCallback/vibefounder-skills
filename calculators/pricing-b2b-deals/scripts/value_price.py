#!/usr/bin/env python3
"""Value-based price band, and price-test log summary. Standard library only.

Usage: python value_price.py band input.json
       python value_price.py log quotes.csv
input.json: {"lines": [{"name": "support hours saved", "low": 60000, "base": 120000, "high": 200000}],
             "shares": [0.1, 0.2, 0.33], "annual_variable_cost": 8000, "min_gross_margin": 0.7, "price": 40000}
  lines = yearly value to the customer. shares, min_gross_margin and price are optional.
quotes.csv: price,outcome[,reaction]   outcome = won | lost_price | lost_other | open ; reaction = too_high | fair | cheap
"""
import csv
import json
import sys
from collections import defaultdict

OUTCOMES = ("won", "lost_price", "lost_other", "open")
REACTIONS = ("too_high", "fair", "cheap")


def band(d):
    for x in d["lines"]:
        if not 0 <= x["low"] <= x["base"] <= x["high"]:
            raise ValueError(f"{x['name']}: need 0 <= low <= base <= high")
    tot = {k: sum(x[k] for x in d["lines"]) for k in ("low", "base", "high")}
    cost, gm = d["annual_variable_cost"], d.get("min_gross_margin", 0)
    if not 0 <= gm < 1 or cost < 0:
        raise ValueError("min_gross_margin must be 0 to below 1; cost >= 0")
    shares = d.get("shares", [0.1, 0.2, 0.25, 0.33, 0.5])
    if any(not 0 < s <= 1 for s in shares):
        raise ValueError("shares must be above 0 and at most 1")
    return tot, {s: {k: v * s for k, v in tot.items()} for s in shares}, cost / (1 - gm)


def log(rows):
    """Per price: quoted, closed, won, share lost on price, revenue per closed pitch, reactions."""
    g, out = defaultdict(list), []
    for r in rows:
        if r["outcome"] not in OUTCOMES:
            raise ValueError(f"unknown outcome {r['outcome']!r}")
        g[float(r["price"])].append(r)
    for p in sorted(g):
        closed = [r for r in g[p] if r["outcome"] != "open"]
        won = sum(r["outcome"] == "won" for r in closed)
        n = len(closed)
        out.append({"price": p, "quoted": len(g[p]), "closed": n, "won": won,
                    "price_loss": sum(r["outcome"] == "lost_price" for r in closed) / n if n else None,
                    "revenue_per_closed": p * won / n if n else None,
                    "reactions": {k: sum((r.get("reaction") or "") == k for r in g[p]) for k in REACTIONS}})
    return out


def main():
    try:
        mode, name = sys.argv[1], sys.argv[2]
        if mode == "band":
            with open(name, encoding="utf-8-sig") as f:
                d = json.load(f)
            tot, table, floor = band(d)
            print("yearly value: " + ", ".join(f"{k} {v:,.0f}" for k, v in tot.items()))
            for s, r in table.items():
                print(f"  {s:.0%} of value: " + ", ".join(f"{k} {v:,.0f}" for k, v in r.items()))
            print(f"cost floor: {floor:,.0f}")
            if d.get("price"):
                print(f"price {d['price']:,.0f}: {d['price'] / tot['base']:.0%} of base value, customer gets {tot['base'] / d['price']:.1f}x back, "
                      f"{'above' if d['price'] >= floor else 'BELOW'} the floor")
        elif mode == "log":
            with open(name, encoding="utf-8-sig", newline="") as f:
                rows = log(list(csv.DictReader(f)))
            for r in rows:
                if not r["closed"]:
                    print(f"{r['price']:,.0f}: {r['quoted']} quoted, none closed, reactions {r['reactions']}")
                    continue
                note = "" if r["closed"] >= 8 else "  (fewer than 8 closed: do not conclude)"
                print(f"{r['price']:,.0f}: won {r['won']}/{r['closed']}, lost on price {r['price_loss']:.0%}, "
                      f"revenue per closed pitch {r['revenue_per_closed']:,.0f}, reactions {r['reactions']}{note}")
        else:
            raise ValueError("mode must be band or log")
    except (IndexError, OSError, KeyError, ValueError, TypeError, ZeroDivisionError) as e:
        sys.exit(f"Input error: {e}\n{__doc__}")


if __name__ == "__main__":
    main()
