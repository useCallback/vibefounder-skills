#!/usr/bin/env python3
"""Exit waterfall with liquidation preferences. Standard library only.

Usage: python waterfall.py input.json
{
 "common": {"Founders": 7000000, "Employees (exercised)": 1000000},
 "preferred": [{"name": "Series A", "shares": 2000000, "invested": 5000000, "multiple": 1,
                "participating": false, "cap_multiple": null, "seniority": 1}],
 "exits": [5000000, 10000000, 25000000, 50000000]
}
Exit values are after debt, deal fees, carve-outs and note repayment. Higher seniority is paid first; equal numbers share pro rata.
participating true = preference plus a share of the rest; cap_multiple limits the total as a multiple of invested.
Each preferred class converts when that pays it more; the script searches for a set where no class wants to switch.
Not modeled: dividends, option strike prices, escrow, earnouts, taxes, side agreements. At most ten preferred classes.
"""
import itertools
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


def pay(common, pref, exit_value, converted):
    left, got = exit_value, {}
    active = [p for i, p in enumerate(pref) if i not in converted]
    for level in sorted({p["seniority"] for p in active}, reverse=True):
        group = [p for p in active if p["seniority"] == level]
        due = sum(p["pref"] for p in group)
        frac = min(1.0, left / due) if due else 0.0
        for p in group:
            got[p["name"]] = p["pref"] * frac
        left = max(0.0, left - due)
    shares, room = dict(common), {}
    for i, p in enumerate(pref):
        if i in converted:
            shares[p["name"]] = p["shares"]
        elif p["participating"]:
            shares[p["name"]] = p["shares"]
            if p["cap"] is not None:
                room[p["name"]] = max(0.0, p["cap"] - got[p["name"]])
    extra = {k: 0.0 for k in shares}
    open_ = {k for k in shares if room.get(k, 1) > 0}
    while left > 1e-9 and open_:
        total = sum(shares[k] for k in open_)
        step = min([left / total] + [(room[k] - extra[k]) / shares[k] for k in open_ if k in room])
        for k in open_:
            extra[k] += step * shares[k]
        left -= step * total
        open_ = {k for k in open_ if k not in room or room[k] - extra[k] > 1e-6}
    return {k: got.get(k, 0.0) + extra.get(k, 0.0) for k in set(got) | set(extra)}


def run(d):
    common = {k: float(v) for k, v in d["common"].items()}
    if not common or any(not math.isfinite(v) or v <= 0 for v in common.values()):
        raise ValueError("common holders need positive shares")
    pref = []
    for p in d.get("preferred", []):
        invested, mult = num(p, "invested"), num(p, "multiple", 0, 20, 1)
        cap = None if p.get("cap_multiple") is None else num(p, "cap_multiple") * invested
        if cap is not None and cap < invested * mult:
            raise ValueError(f"cap_multiple is below the preference for {p['name']}")
        pref.append({"name": p["name"], "shares": num(p, "shares", open_lo=True), "pref": invested * mult,
                     "participating": bool(p.get("participating")), "cap": cap, "seniority": num(p, "seniority", default=1)})
    if len(pref) > 10 or len({p["name"] for p in pref} | set(common)) != len(pref) + len(common):
        raise ValueError("at most ten preferred classes; all names must differ")
    out = []
    for x in d["exits"]:
        x = float(x)
        if not math.isfinite(x) or x < 0:
            raise ValueError("exits must be zero or more")
        sets = (set(c) for size in range(len(pref), -1, -1) for c in itertools.combinations(range(len(pref)), size))
        for conv in sets:
            base = pay(common, pref, x, conv)
            # convert only if strictly better; keep the preference only if at least as good
            if all((base[p["name"]] > pay(common, pref, x, conv - {i})[p["name"]] + 1e-6) if i in conv else
                   (base[p["name"]] >= pay(common, pref, x, conv | {i})[p["name"]] - 1e-6) for i, p in enumerate(pref)):
                break
        else:
            raise ValueError(f"no stable conversion choice found at exit {x}")
        if abs(sum(base.values()) - x) > 1e-3 * max(1, x):
            raise ValueError(f"payout does not add up at exit {x}; check inputs")
        out.append({"exit": x, "converts": [p["name"] for i, p in enumerate(pref) if i in conv],
                    "payout": {k: round(v, 2) for k, v in sorted(base.items())}})
    return {"results": out}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
