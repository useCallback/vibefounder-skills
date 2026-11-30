#!/usr/bin/env python3
"""Rank customer segments by summed ranks, with a minimum sample and drop-one sensitivity. Standard library only.

Usage: python rank_segments.py input.json
{"min_customers": 5, "metrics": {"cac": "low", "retention": "high"},
 "segments": [{"name": "Dentists", "customers": 8, "cac": 200, "retention": 0.9}, ...]}
Each metric is "high" or "low" (which is better). Ties share the average rank. Lower total is hotter.
A metric missing for any ranked segment is left out for all and reported.
"""
import json
import sys


def ranks(values, better):
    if better == "high":
        values = [-v for v in values]
    s = sorted(values)
    return [(2 * s.index(v) + s.count(v) + 1) / 2 for v in values]


def total(segs, metrics):
    cols = [ranks([g[m] for g in segs], b) for m, b in metrics.items()]
    return [sum(c[i] for c in cols) for i in range(len(segs))]


def winners(segs, metrics):
    t = total(segs, metrics)
    return sorted(g["name"] for g, v in zip(segs, t) if v == min(t))


def run(d):
    metrics, floor = dict(d["metrics"]), d.get("min_customers", 5)
    if not metrics or any(b not in ("high", "low") for b in metrics.values()):
        raise ValueError("metrics must map names to 'high' or 'low'")
    segs = [g for g in d["segments"] if g["customers"] >= floor]
    small = [g["name"] for g in d["segments"] if g["customers"] < floor]
    if len(segs) < 2:
        raise ValueError(f"need at least two segments with {floor}+ customers")
    dropped = [m for m in metrics if any(g.get(m) is None for g in segs)]
    metrics = {m: b for m, b in metrics.items() if m not in dropped}
    if not metrics:
        raise ValueError("no metric is known for every segment")
    t = total(segs, metrics)
    order = sorted(zip(t, [g["name"] for g in segs]))
    top = winners(segs, metrics)
    sens = {m: winners(segs, {k: v for k, v in metrics.items() if k != m}) for m in metrics} if len(metrics) > 1 else {}
    return {"ranking": [{"segment": n, "rank_sum": v} for v, n in order], "top": top, "top_when_metric_removed": sens,
            "top_is_stable": bool(sens) and all(w == top for w in sens.values()), "too_small_to_rank": small, "metrics_left_out": dropped}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except KeyError as e:
        sys.exit(f"error: missing {e}")
    except (OSError, ValueError, TypeError) as e:
        sys.exit(f"error: {e}")
