"""Chance that at least one of several tests succeeds.

Usage: python portfolio.py 0.05 --tests 10          chance with 10 tests
       python portfolio.py 0.05 --target 0.9        tests needed for a 90 percent chance
Assumes independent tests with the same chance. If they share one cause of failure,
the real chance can fall as low as that of a single test; both are printed.
"""
import argparse
import json
import math
import sys


def at_least_one(p, n):
    if not 0 < p < 1:
        raise ValueError("p must be between 0 and 1")
    if n < 1 or int(n) != n:
        raise ValueError("tests must be a whole number >= 1")
    return {"tests": int(n), "if_independent_pct": round(100 * (1 - (1 - p) ** n), 1),
            "if_fully_linked_pct": round(100 * p, 1)}


def tests_needed(p, target):
    if not (0 < p < 1 and 0 < target < 1):
        raise ValueError("p and target must be between 0 and 1")
    n = max(1, math.ceil(math.log(1 - target) / math.log(1 - p)))
    while n > 1 and 1 - (1 - p) ** (n - 1) >= target - 1e-12:
        n -= 1
    return at_least_one(p, n)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("p", type=float)
    g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--tests", type=int)
    g.add_argument("--target", type=float)
    x = a.parse_args()
    try:
        print(json.dumps(at_least_one(x.p, x.tests) if x.tests is not None else tests_needed(x.p, x.target)))
    except ValueError as e:
        sys.exit(f"error: {e}")
