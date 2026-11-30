#!/usr/bin/env python3
"""Compare growth of contacted and held-out accounts. Standard library only, no network.

Usage: python uplift.py data.json
{"randomized": true,
 "contacted": [{"start": 100, "end": 130}, ...], "control": [{"start": 90, "end": 95}, ...]}
start/end: spend or usage per account at the start and end of the same period.
Include every contacted account, also those that never replied. Churned accounts have end 0.
Reports the difference in mean per-account growth with a 95% Welch interval.
"""
import json
import math
import sys


def t_crit(df):
    """Two-sided 95% Student t value (Simpson integration plus bisection)."""
    k = math.exp(math.lgamma((df + 1) / 2) - math.lgamma(df / 2)) / math.sqrt(df * math.pi)

    def half(t, n=2000):  # area from 0 to t; x = sqrt(df) * tan(u) keeps heavy tails accurate
        top = math.atan(t / math.sqrt(df))
        h = top / n

        def g(u):
            return k * math.sqrt(df) * math.cos(u) ** (df - 1)
        return h / 3 * (g(0) + g(top) + sum((4 if i % 2 else 2) * g(i * h) for i in range(1, n)))

    lo, hi = 0.0, 1000.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if half(mid) < 0.475 else (lo, mid)
    return hi


def growth(rows, name):
    if not isinstance(rows, list) or len(rows) < 2:
        raise ValueError(f"{name}: need at least 2 accounts")
    for r in rows:
        for k in ("start", "end"):
            v = r.get(k)
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
                raise ValueError(f"{name}: {k} must be a number, 0 or more")
        if r["start"] <= 0:
            raise ValueError(f"{name}: start must be above 0 (growth is undefined from zero)")
    return [r["end"] / r["start"] - 1 for r in rows]


def mean_var(x):
    m = sum(x) / len(x)
    return m, sum((v - m) ** 2 for v in x) / (len(x) - 1)


def compare(d):
    if not isinstance(d, dict):
        raise ValueError("top level must be an object")
    a, b = growth(d.get("contacted"), "contacted"), growth(d.get("control"), "control")
    (ma, va), (mb, vb) = mean_var(a), mean_var(b)
    pa, pb = va / len(a), vb / len(b)
    diff = ma - mb
    low = high = diff
    if pa + pb > 0:
        df = (pa + pb) ** 2 / (pa ** 2 / (len(a) - 1) + pb ** 2 / (len(b) - 1))
        w = t_crit(df) * math.sqrt(pa + pb)
        low, high = diff - w, diff + w
    warn = []
    if d.get("randomized") is not True:
        warn.append("accounts were not randomly assigned: this is a comparison, not proof of cause")
    if min(len(a), len(b)) < 20:
        warn.append("under 20 accounts in a group (house rule): treat the interval as rough")
    verdict = "contacted accounts grew more" if low > 0 else "contacted accounts grew less" if high < 0 else "no clear difference"
    return {"contacted_growth": round(ma, 4), "control_growth": round(mb, 4), "uplift": round(diff, 4),
            "interval_95": [round(low, 4), round(high, 4)], "verdict": verdict, "warnings": warn}


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            print(json.dumps(compare(json.load(f)), indent=2))
    except (OSError, ValueError, AttributeError, TypeError) as e:
        sys.exit(f"Input error: {e}")
