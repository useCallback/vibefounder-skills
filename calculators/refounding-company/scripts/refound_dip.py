"""Does cash survive a rebuild while revenue falls?

Usage: python refound_dip.py input.json
{"cash": 1200000, "monthly_revenue": 50000, "monthly_costs": 90000,
 "revenue_loss_pct": 60, "loss_over_months": 6, "rebuild_months": 12, "buffer_months": 6}
monthly_costs = all costs during the rebuild, including cost of serving customers.
Revenue falls in a straight line over loss_over_months, then stays there. No new revenue is
assumed and cash is measured at month ends.
"""
import json
import sys

KEYS = ("cash", "monthly_revenue", "monthly_costs", "revenue_loss_pct", "loss_over_months", "rebuild_months", "buffer_months")


def dip(d):
    for k in KEYS:
        if isinstance(d.get(k), bool) or not isinstance(d.get(k), (int, float)) or d[k] < 0:
            raise ValueError(f"{k} must be a number >= 0")
    if d["revenue_loss_pct"] > 100 or any(d[k] != int(d[k]) for k in KEYS[4:]) or d["loss_over_months"] < 1 or d["rebuild_months"] < 1:
        raise ValueError("loss must be <= 100; months must be whole; loss_over_months and rebuild_months >= 1")
    need, cash, out_month, at_rebuild = int(d["rebuild_months"] + d["buffer_months"]), d["cash"], None, None
    for m in range(1, need + 1):
        rev = d["monthly_revenue"] * (1 - d["revenue_loss_pct"] / 100 * min(m / d["loss_over_months"], 1))
        cash += rev - d["monthly_costs"]
        if m == d["rebuild_months"]:
            at_rebuild = round(cash, 2)
        if cash < 0 and out_month is None:
            out_month = m
    worst = d["monthly_costs"] - d["monthly_revenue"] * (1 - d["revenue_loss_pct"] / 100)
    return {"months_needed": need, "cash_at_rebuild_end": at_rebuild, "cash_at_buffer_end": round(cash, 2),
            "cash_out_month": out_month, "survives": out_month is None,
            "months_if_full_loss_now": round(d["cash"] / worst, 1) if worst > 0 else None}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as fh:
            print(json.dumps(dip(json.load(fh)), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
