#!/usr/bin/env python3
"""Revenue range implied by a presale count, with a 95% Wilson interval. Standard library only.

Usage: python presale.py --signed 12 --called 20 --eligible 300 --price 1200
signed = customers who committed at the stated price. eligible = customers like the ones called. price = yearly.
The interval covers sampling luck only. It cannot correct for calling the friendliest customers.
"""
import argparse
import json
import math
import sys


def run(signed, called, eligible, price):
    if called <= 0 or not 0 <= signed <= called or eligible < 0 or price < 0:
        raise ValueError("need 0 <= signed <= called, called > 0, and non-negative eligible and price")
    z, n, p = 1.96, called, signed / called
    mid, half = (p + z * z / (2 * n)) / (1 + z * z / n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    r = {"low": max(0, mid - half), "observed": p, "high": min(1, mid + half)}
    return {"rate_pct": {k: round(100 * v, 1) for k, v in r.items()}, "yearly_revenue": {k: round(v * eligible * price) for k, v in r.items()}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("signed", "called", "eligible"):
        a.add_argument("--" + k, type=int, required=True)
    a.add_argument("--price", type=float, required=True)
    n = a.parse_args()
    try:
        print(json.dumps(run(n.signed, n.called, n.eligible, n.price), indent=2))
    except ValueError as e:
        sys.exit(f"error: {e}")
