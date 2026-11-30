#!/usr/bin/env python3
"""Per-founder acquisition payout: upfront, re-vested and top-up value. Standard library only.

Usage: python payout.py input.json
{
 "price_scenarios": {"low": 0.5, "base": 1.0, "high": 1.3},
 "founders": [{"name": "Stayer", "cash": 2000000, "free_stock": 1000000, "revested_stock": 3000000, "top_up_stock": 1000000,
               "stay_probability_by_year": [1.0, 0.8, 0.6]}]
}
cash and stock are this founder's own amounts after preferences, escrow and carve-outs (see waterfall.py in explaining-term-sheets).
price_scenarios multiply stock at signing value. stay_probability_by_year[i] = chance of still being employed at the end of year i+1.
Re-vested and top-up stock are assumed to vest in equal yearly parts. Not modeled: tax, lock-up discount, acceleration, earnouts.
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
    prices = {k: float(v) for k, v in d["price_scenarios"].items()}
    if not prices or any(not math.isfinite(v) or v < 0 for v in prices.values()):
        raise ValueError("price_scenarios must be zero or more")
    out = []
    for f in d["founders"]:
        p = [float(x) for x in f["stay_probability_by_year"]]
        if not p or any(not 0 <= x <= 1 for x in p) or any(b > a for a, b in zip(p, p[1:])):
            raise ValueError("stay probabilities must be 0 to 1 and must not rise over time")
        stay = sum(p) / len(p)
        cash, free = num(f, "cash", default=0), num(f, "free_stock", default=0)
        locked = num(f, "revested_stock", default=0) + num(f, "top_up_stock", default=0)
        headline = cash + free + locked
        out.append({"name": f["name"], "headline_at_signing_price": round(headline, 2),
                    "share_of_headline_that_depends_on_staying": round(locked / headline, 4) if headline else None,
                    "if_leaves_before_first_vest": {k: round(cash + free * m, 2) for k, m in prices.items()},
                    "probability_weighted": {k: round(cash + (free + locked * stay) * m, 2) for k, m in prices.items()},
                    "if_stays_to_the_end": {k: round(cash + (free + locked) * m, 2) for k, m in prices.items()}})
    return {"founders": out, "note": "Before tax. Probabilities are the founder's guesses."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
