#!/usr/bin/env python3
"""Price realization and discount scatter by segment. Standard library only.

Usage: python price_audit.py deals.csv [--gap 0.15]
CSV columns: deal,segment,list,paid,outcome[,cycle_days]   outcome = won | lost | open ; list and paid on the same yearly basis.
Discounts use won deals only. An outlier is a won deal more than --gap away from its segment's median discount.
"""
import argparse
import csv
import statistics as st
import sys
from collections import defaultdict


def audit(rows, gap=0.15):
    g, out = defaultdict(list), []
    for r in rows:
        if r["outcome"] not in ("won", "lost", "open"):
            raise ValueError(f"deal {r['deal']}: outcome must be won, lost or open")
        lst = float(r["list"])
        paid = float(r["paid"]) if r["outcome"] == "won" else 0.0
        if lst <= 0 or paid < 0:
            raise ValueError(f"deal {r['deal']}: list must be above 0 and paid >= 0")
        g[r["segment"]].append({"deal": r["deal"], "list": lst, "paid": paid, "outcome": r["outcome"], "disc": 1 - paid / lst,
                                "cycle": float(r["cycle_days"]) if r.get("cycle_days") else None})
    for seg in sorted(g):
        won = [x for x in g[seg] if x["outcome"] == "won"]
        closed = sum(x["outcome"] != "open" for x in g[seg])
        if not won:
            out.append({"segment": seg, "won": 0, "closed": closed})
            continue
        ds = [x["disc"] for x in won]
        med, cyc = st.median(ds), [x["cycle"] for x in won if x["cycle"] is not None]
        out.append({"segment": seg, "won": len(won), "closed": closed,
                    "realization": sum(x["paid"] for x in won) / sum(x["list"] for x in won),
                    "median_discount": med, "min_discount": min(ds), "max_discount": max(ds), "over_half": sum(d > 0.5 for d in ds),
                    "median_cycle": st.median(cyc) if cyc else None,
                    "outliers": [(x["deal"], x["disc"]) for x in won if abs(x["disc"] - med) > gap + 1e-9]})
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv"); p.add_argument("--gap", type=float, default=0.15)
    a = p.parse_args()
    try:
        with open(a.csv, encoding="utf-8-sig", newline="") as f:
            res = audit(list(csv.DictReader(f)), a.gap)
        if not res:
            raise ValueError("no rows")
    except (OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}")
    for r in res:
        if not r["won"]:
            print(f"{r['segment']}: no won deals ({r['closed']} closed)")
            continue
        cyc = "" if r["median_cycle"] is None else f", median cycle {r['median_cycle']:.0f} days"
        print(f"{r['segment']}: won {r['won']}/{r['closed']}, realization {r['realization']:.0%}, discount median {r['median_discount']:.0%} "
              f"(range {r['min_discount']:.0%} to {r['max_discount']:.0%}), over 50%: {r['over_half']}{cyc}")
        for d, x in r["outliers"]:
            print(f"  outlier {d}: {x:.0%}")
        if r["won"] < 8:
            print("  fewer than 8 won deals: read the list, not the statistics")


if __name__ == "__main__":
    main()
