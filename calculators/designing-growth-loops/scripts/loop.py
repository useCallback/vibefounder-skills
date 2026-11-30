#!/usr/bin/env python3
"""Referral/viral loop: K factor, step sensitivity, cycle simulation. Standard library only.

Usage: python loop.py input.json
{"steps": [{"name": "share of users who invite", "value": 0.2}, {"name": "invites each", "value": 5},
           {"name": "click", "value": 0.4}, {"name": "signup", "value": 0.5}],
 "seed_users": 1000, "cycles": 8, "cycle_retention": 0.8, "target_k": 0.5}
Every step is "per unit of the step before". Rates are 0-1; counts (invites each) may be above 1.
K = product of the steps = new users each new user brings in one cycle. cycle_retention = share still active one cycle later.
"""
import json
import sys


def k_factor(steps):
    k = 1.0
    for s in steps:
        if s["value"] < 0:
            raise ValueError(f"{s['name']}: value must be >= 0")
        k *= s["value"]
    return k


def needed(steps, target):
    """(name, value, value that step alone needs for target K; None if another step is zero)."""
    out = []
    for i, s in enumerate(steps):
        rest = k_factor(steps[:i] + steps[i + 1:])
        out.append((s["name"], s["value"], target / rest if rest else None))
    return out


def simulate(seed, k, retention, cycles):
    """(new, active, ever) per cycle; cycle 0 = seed. Only the newest users invite; no fatigue or saturation."""
    new, active, ever = float(seed), float(seed), float(seed)
    out = [(new, active, ever)]
    for _ in range(cycles):
        new *= k
        active = active * retention + new
        ever += new
        out.append((new, active, ever))
    return out


def main():
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            d = json.load(f)
        k = k_factor(d["steps"])
        if not d["steps"] or not 0 <= d["cycle_retention"] <= 1 or d["seed_users"] < 0 or d["cycles"] < 0:
            raise ValueError("steps required; cycle_retention must be 0-1; seed_users and cycles >= 0")
    except (IndexError, OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}\n{__doc__}")
    print(f"K = {k:.3f}")
    if k < 1:
        print(f"each user from elsewhere becomes {1 / (1 - k):.2f} users in total, if nothing fatigues")
    for t, (n, a, e) in enumerate(simulate(d["seed_users"], k, d["cycle_retention"], d["cycles"])):
        print(f"  cycle {t}: new {n:,.0f}, active {a:,.0f}, ever {e:,.0f}")
    if d.get("target_k"):
        print(f"to reach K={d['target_k']} by changing one step only:")
        for name, v, x in needed(d["steps"], d["target_k"]):
            if x is None:
                note = "impossible (another step is zero)"
            else:
                note = f"{x:.3g}" + (f" (x{x / v:.2f})" if v else "")
            print(f"  {name}: {v} -> {note}")


if __name__ == "__main__":
    main()
