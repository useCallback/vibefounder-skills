"""Compare each category's defect rate with all other categories.

Usage: python defect_rates.py input.csv      columns: category,orders,defects
Adds a 95% Wilson interval. Marks rows with fewer than 30 orders or 5 defects as thin (house rule).
"""
import csv
import json
import math
import sys


def wilson(k, n, z=1.96):
    p, d = k / n, 1 + z * z / n
    mid, half = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return round(100 * max(0, (mid - half) / d), 1), round(100 * min(1, (mid + half) / d), 1)


def compare(rows):
    seen = {}
    for r in rows:
        try:
            c, n, k = r["category"].strip(), int(r["orders"]), int(r["defects"])
        except (KeyError, TypeError, ValueError, AttributeError):
            raise ValueError(f"bad row {r}: need category, orders, defects as whole numbers")
        if n < 1 or not 0 <= k <= n:
            raise ValueError(f"{c}: need orders >= 1 and 0 <= defects <= orders")
        if c in seen:
            raise ValueError(f"{c}: duplicate category")
        seen[c] = (n, k)
    if len(seen) < 2:
        raise ValueError("need at least two categories")
    total_n, total_k = sum(v[0] for v in seen.values()), sum(v[1] for v in seen.values())
    out = []
    for c, (n, k) in seen.items():
        rest = (total_k - k) / (total_n - n)
        out.append({"category": c, "rate_pct": round(100 * k / n, 2), "interval_pct": wilson(k, n),
                    "others_pct": round(100 * rest, 2),
                    "relative_change_pct": round(100 * (k / n / rest - 1), 1) if rest else None,
                    "thin": n < 30 or k < 5})
    out.sort(key=lambda r: -r["rate_pct"])
    return {"overall_pct": round(100 * total_k / total_n, 2), "categories": out}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as fh:
            print(json.dumps(compare(list(csv.DictReader(fh))), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
