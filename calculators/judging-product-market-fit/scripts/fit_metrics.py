#!/usr/bin/env python3
"""NPS, disappointment share, cohort renewal and retention-curve shape. Standard library only.

Usage: python fit_metrics.py input.json   (every key optional; give at least one)
{"nps_scores": [10, 9, 7, 3], "disappointed": {"very": 9, "somewhat": 8, "not": 5},
 "renewals": [{"cohort": "2026-Q1", "eligible": 20, "renewed": 17}],
 "curve": {"periods": [1, 3, 7, 30], "active_share": [0.5, 0.4, 0.35, 0.34]}}
A curve counts as flattening when its last two declines are each under 2% of the previous value per period unit
(house rule; the unit is whatever "periods" uses, so day and month curves are not comparable).
"""
import json
import sys

SMALL = 30  # house rule: label survey results below this many answers as a small sample


def nps(scores):
    if not scores or any(isinstance(s, bool) or not isinstance(s, (int, float)) or not 0 <= s <= 10 for s in scores):
        raise ValueError("nps_scores must be a non-empty list of numbers 0-10")
    n, p, d = len(scores), sum(s >= 9 for s in scores), sum(s <= 6 for s in scores)
    return {"n": n, "promoters": p, "passives": n - p - d, "detractors": d, "nps": round(100 * (p - d) / n, 1), "small_sample": n < SMALL}


def disappointed(c):
    v, s, x = (int(c[k]) for k in ("very", "somewhat", "not"))
    if min(v, s, x) < 0 or v + s + x == 0:
        raise ValueError("disappointed counts must be non-negative with at least one answer")
    n = v + s + x
    return {"n": n, "very_pct": round(100 * v / n, 1), "meets_40_pct": v / n >= 0.4, "small_sample": n < SMALL}


def renewals(rows):
    out = []
    for r in rows:
        e, k = int(r["eligible"]), int(r["renewed"])
        if e <= 0 or not 0 <= k <= e:
            raise ValueError(f"cohort {r.get('cohort')}: need 0 <= renewed <= eligible and eligible > 0")
        out.append({"cohort": r.get("cohort"), "renewed_of_eligible": f"{k}/{e}", "renewal_pct": round(100 * k / e, 1)})
    return out


def curve(c):
    t, a = c["periods"], c["active_share"]
    if len(t) != len(a) or len(t) < 3 or any(y <= x for x, y in zip(t, t[1:])) or any(not 0 <= v <= 1 for v in a):
        raise ValueError("curve needs 3+ increasing periods and matching active_share values 0-1")
    drops = [round((a[i] - a[i + 1]) / a[i] / (t[i + 1] - t[i]) * 100, 2) if a[i] else 100.0 for i in range(len(a) - 1)]
    return {"decline_pct_per_period": drops, "flattening": a[-1] > 0 and all(d < 2 for d in drops[-2:]), "last_active_pct": round(a[-1] * 100, 1)}


def run(d):
    fns = {"nps_scores": ("nps", nps), "disappointed": ("disappointed", disappointed), "renewals": ("renewals", renewals), "curve": ("curve", curve)}
    unknown = set(d) - set(fns)
    if unknown or not d:
        raise ValueError(f"unknown keys {sorted(unknown)}" if unknown else "give at least one of: " + ", ".join(fns))
    return {fns[k][0]: fns[k][1](v) for k, v in d.items()}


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
