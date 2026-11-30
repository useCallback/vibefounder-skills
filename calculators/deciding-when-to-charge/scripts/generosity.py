#!/usr/bin/env python3
"""Charge more now, or stay generous and grow faster? Standard library only.

Usage: python generosity.py --revenue 1000 --growth 5 --factor 0.5 [--generous-growth 6] [--weeks 104] [--cash 200000 --weekly-cost 4000]
revenue = run rate today at full price. growth = % per WEEK at full price.
factor = share of that revenue kept if generous. generous-growth = % per week if generous.
--revenue-period week|month (default month = 52/12 weeks) matters only for the cash check.
"""
import argparse
import math
import sys


def delay_weeks(factor, growth):
    """Weeks the generous path lags if both grow at the same rate."""
    if not 0 < factor <= 1 or growth <= 0:
        raise ValueError("factor must be above 0 and at most 1, growth above 0")
    return math.log(1 / factor) / math.log(1 + growth)


def crossover_weeks(factor, growth, generous):
    """Weeks until the generous path's revenue overtakes, or None."""
    if generous <= growth:
        return 0.0 if factor == 1 and generous == growth else None
    return math.log(1 / factor) / math.log((1 + generous) / (1 + growth))


def lowest_cash(cash, cost, revenue_week, growth, weeks):
    """(lowest cash, week of low). Week w collects revenue_week x (1 + growth)^w."""
    low, when = cash, 0
    for w in range(1, weeks + 1):
        cash += revenue_week * (1 + growth) ** w - cost
        if cash < low:
            low, when = cash, w
    return low, when


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("revenue", "growth", "factor"):
        p.add_argument("--" + k, type=float, required=True)
    p.add_argument("--generous-growth", type=float); p.add_argument("--weeks", type=int, default=104)
    p.add_argument("--cash", type=float); p.add_argument("--weekly-cost", type=float)
    p.add_argument("--revenue-period", choices=["week", "month"], default="month")
    a = p.parse_args()
    try:
        g, f = a.growth / 100, a.factor
        gg = g if a.generous_growth is None else a.generous_growth / 100
        if a.revenue <= 0 or a.weeks < 1 or gg <= -1:
            raise ValueError("revenue above 0, weeks at least 1, generous-growth above -100")
        if (a.cash is None) != (a.weekly_cost is None):
            raise ValueError("--cash and --weekly-cost go together")
        print(f"same growth: the generous path is {delay_weeks(f, g):.1f} weeks behind")
        x = crossover_weeks(f, g, gg)
        print("generous path never catches up at these rates" if x is None else f"generous path catches up in week {x:.0f}")
        print(f"after {a.weeks} weeks: full price {a.revenue * (1 + g) ** a.weeks:,.0f}, generous {a.revenue * f * (1 + gg) ** a.weeks:,.0f}")
        if a.cash is not None:
            rw = a.revenue * 12 / 52 if a.revenue_period == "month" else a.revenue
            for n, r, k in (("full price", rw, g), ("generous", rw * f, gg)):
                low, w = lowest_cash(a.cash, a.weekly_cost, r, k, a.weeks)
                print(f"  {n}: lowest cash {low:,.0f} in week {w}" + ("  RUNS OUT" if low < 0 else ""))
    except ValueError as e:
        sys.exit(f"Input error: {e}")


if __name__ == "__main__":
    main()
