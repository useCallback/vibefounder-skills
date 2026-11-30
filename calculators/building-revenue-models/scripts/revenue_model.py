#!/usr/bin/env python3
"""Recurring-revenue simulator: channels x conversion chain x price x churn. Standard library only.

Usage: python revenue_model.py input.json
{"start_customers": 50, "monthly_churn": 0.05, "price": 30, "months": 24,
 "channels": [{"name": "partners", "leads": 100, "rates": [0.4, 0.25], "lag_months": 0}]}
leads = leads per month (held constant); rates = each conversion step (0-1); price = average revenue per customer per month.
"""
import json
import sys


def check(d):
    if not d["channels"]:
        raise ValueError("at least one channel is required")
    if not 0 <= d["monthly_churn"] <= 1:
        raise ValueError("monthly_churn must be between 0 and 1")
    if d["price"] < 0 or d["start_customers"] < 0 or d["months"] < 1:
        raise ValueError("price and start_customers must be >= 0, months >= 1")
    for c in d["channels"]:
        if c["leads"] < 0 or any(not 0 <= r <= 1 for r in c["rates"]) or c.get("lag_months", 0) < 0:
            raise ValueError(f"channel {c['name']}: leads >= 0, rates 0-1, lag >= 0")


def channel_new(c):
    x = c["leads"]
    for r in c["rates"]:
        x *= r
    return x


def simulate(d, months=None):
    """Customers at the end of months 0..n."""
    out = [float(d["start_customers"])]
    for t in range(1, (months or d["months"]) + 1):
        new = sum(channel_new(c) for c in d["channels"] if t > c.get("lag_months", 0))
        out.append(out[-1] * (1 - d["monthly_churn"]) + new)
    return out


def plateau(d):
    new = sum(channel_new(c) for c in d["channels"])
    return None if d["monthly_churn"] == 0 else new / d["monthly_churn"]


def month_to_90(d):
    p = plateau(d)
    if not p:
        return None
    return next((t for t, c in enumerate(simulate(d, 600)) if c >= 0.9 * p), None)


def tornado(d):
    """Final-month revenue change when one lever improves 10% (churn falls 10%)."""
    base, out = simulate(d)[-1] * d["price"], []

    def run(name, change):
        e = json.loads(json.dumps(d))
        change(e)
        out.append((name, simulate(e)[-1] * e["price"] - base))

    run("price +10%", lambda e: e.update(price=e["price"] * 1.1))
    run("churn -10%", lambda e: e.update(monthly_churn=e["monthly_churn"] * 0.9))
    for i, c in enumerate(d["channels"]):
        run(f"{c['name']}: leads +10%", lambda e, i=i: e["channels"][i].update(leads=e["channels"][i]["leads"] * 1.1))
        for j in range(len(c["rates"])):
            def ch(e, i=i, j=j):
                e["channels"][i]["rates"][j] = min(1, e["channels"][i]["rates"][j] * 1.1)
            run(f"{c['name']}: step {j + 1} +10%", ch)
    return base, sorted(out, key=lambda x: -x[1])


def main():
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            d = json.load(f)
        check(d)
    except (IndexError, OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}\n{__doc__}")
    for c in d["channels"]:
        print(f"{c['name']}: {channel_new(c):.2f} new customers/month")
    for t, c in enumerate(simulate(d)):
        print(f"month {t}: {c:,.1f} customers, {c * d['price']:,.0f} revenue/month")
    if d["monthly_churn"]:
        print(f"\nlifetime {1 / d['monthly_churn']:.1f} months; lifetime revenue {d['price'] / d['monthly_churn']:,.0f} per customer")
        print(f"plateau {plateau(d):,.0f} customers; first at 90% of it in month {month_to_90(d)} (leads held constant)")
    base, rows = tornado(d)
    print(f"\nmonth {d['months']} revenue {base:,.0f}; effect of a 10% improvement in one lever:")
    for n, x in rows:
        print(f"  {n}: {x:+,.0f}")


if __name__ == "__main__":
    main()
