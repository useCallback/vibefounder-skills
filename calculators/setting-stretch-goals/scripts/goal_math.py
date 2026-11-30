"""Back out drivers from a large target, find the growth needed, score past goals.

Usage: python goal_math.py profit --value 100000000000 --multiple 20
       python goal_math.py customers --revenue 100000000 --price 12000
       python goal_math.py growth --now 1000000 --target 100000000 --years 5
       python goal_math.py score --results 0.7 1 0.4
"""
import argparse
import json
import math
import sys


def _pos(**kw):
    for k, v in kw.items():
        if not v > 0 or not math.isfinite(v):
            raise ValueError(f"{k} must be > 0")


def profit(value, multiple):
    _pos(value=value, multiple=multiple)
    return {"annual_profit_needed": round(value / multiple, 2)}


def customers(revenue, price):
    _pos(revenue=revenue, price=price)
    return {"customers_needed": math.ceil(revenue / price - 1e-9)}


def growth(now, target, years):
    _pos(now=now, target=target, years=years)
    f = target / now
    return {"total_multiple": round(f, 2), "yearly_growth_pct": round(100 * (f ** (1 / years) - 1), 1),
            "monthly_growth_pct": round(100 * (f ** (1 / (12 * years)) - 1), 2)}


def score(results):
    if not results or any(r < 0 for r in results):
        raise ValueError("results must be numbers >= 0")
    m = sum(results) / len(results)
    note = ("every goal hit: no stretch" if all(r >= 1 for r in results)
            else "near the 0.7 stretch average" if 0.6 <= m <= 0.8
            else "above the stretch average: are goals safe?" if m > 0.8 else "below the stretch average: warning")
    return {"goals": len(results), "average": round(m, 2), "hit_fully": sum(r >= 1 for r in results), "note": note}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="cmd", required=True)
    for cmd, args in {"profit": ["value", "multiple"], "customers": ["revenue", "price"],
                      "growth": ["now", "target", "years"]}.items():
        p = s.add_parser(cmd)
        for k in args:
            p.add_argument(f"--{k}", type=float, required=True)
    s.add_parser("score").add_argument("--results", type=float, nargs="+", required=True)
    kw = vars(a.parse_args())
    try:
        print(json.dumps(globals()[kw.pop("cmd")](**kw)))
    except ValueError as e:
        sys.exit(f"error: {e}")
