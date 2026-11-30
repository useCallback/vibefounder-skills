#!/usr/bin/env python3
"""Pull rate from coded demand events, with counts and a 95% Wilson interval. Standard library only.

Usage: python pull_rate.py events.json
[{"id": "call-1", "person": "A", "code": "PULL", "connected": false, "cost": ["money"]}, ...]
code: PULL, POLITE, REJECT or UNTESTED. connected: friend, batchmate, investor network or similar.
cost (PULL only): any of money, data, time, reputation. POLITE counts as zero. UNTESTED is left out of the rate.
A person with several events counts once, by the strongest event: PULL, then REJECT, POLITE, UNTESTED (house rule).
"""
import json
import math
import sys

ORDER = ["PULL", "REJECT", "POLITE", "UNTESTED"]
COSTS = {"money", "data", "time", "reputation"}


def wilson(k, n, z=1.96):
    p, zz = k / n, z * z
    mid, half = (p + zz / (2 * n)) / (1 + zz / n), z * math.sqrt(p * (1 - p) / n + zz / (4 * n * n)) / (1 + zz / n)
    return round(100 * max(0, mid - half), 1), round(100 * min(1, mid + half), 1)


def run(events):
    if not isinstance(events, list) or not events:
        raise ValueError("input must be a non-empty list of events")
    people, costly, pulls = {}, 0, 0
    for i, e in enumerate(events):
        if e.get("code") not in ORDER:
            raise ValueError(f"event {i}: code must be one of {ORDER}")
        if not isinstance(e.get("connected"), bool) or not e.get("person"):
            raise ValueError(f"event {i}: need person and connected true/false")
        bad = set(e.get("cost", [])) - COSTS
        if bad:
            raise ValueError(f"event {i}: unknown cost {sorted(bad)}")
        if e["code"] == "PULL":
            pulls += 1
            costly += bool(e.get("cost"))
        p = people.setdefault(e["person"], {"code": e["code"], "connected": e["connected"]})
        p["connected"] = p["connected"] or e["connected"]
        if ORDER.index(e["code"]) < ORDER.index(p["code"]):
            p["code"] = e["code"]

    def count(conn):
        return {c: sum(1 for p in people.values() if p["code"] == c and p["connected"] == conn) for c in ORDER}

    cold = count(False)
    n = cold["PULL"] + cold["POLITE"] + cold["REJECT"]
    return {"unconnected_people": cold, "connected_people": count(True),
            "pull_rate_unconnected": f"{cold['PULL']}/{n}" if n else "no tested unconnected people",
            "pull_rate_pct": round(100 * cold["PULL"] / n, 1) if n else None,
            "interval_95_pct": wilson(cold["PULL"], n) if n else None,
            "costly_pull_events": f"{costly}/{pulls}", "small_sample": n < 10}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (OSError, ValueError, AttributeError) as e:
        sys.exit(f"error: {e}")
