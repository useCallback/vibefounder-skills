#!/usr/bin/env python3
"""Share of a company's present value that comes after year N. Standard library only.

Usage: python pv_share.py --growth 0.6 --discount 0.3 --fade 15 [--terminal 0.03] [--after 10]
Cash flow in year 1 is 1. Yearly growth moves in a straight line from --growth to --terminal over --fade years, then stays.
--fade 0 means terminal growth from year 1. The answer depends mostly on these guesses: run several.
"""
import argparse
import sys


def share(growth, discount, fade, terminal=0.03, after=10):
    if discount <= terminal:
        raise ValueError("discount must be above terminal growth, otherwise value is infinite")
    if fade < 0 or after < 1 or growth <= -1 or terminal <= -1:
        raise ValueError("fade >= 0, after >= 1, growth and terminal above -1")
    cf, pv, late, last = 1.0, 0.0, 0.0, max(fade, after) + 1
    for t in range(1, last):
        v = cf / (1 + discount) ** t
        pv += v
        late += v if t > after else 0
        cf *= 1 + (growth + (terminal - growth) * (t - 1) / fade if t <= fade else terminal)
    tail = cf / (discount - terminal) / (1 + discount) ** (last - 1)
    return (late + tail) / (pv + tail)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("growth", "discount"):
        a.add_argument("--" + k, type=float, required=True)
    a.add_argument("--fade", type=int, required=True)
    a.add_argument("--terminal", type=float, default=0.03)
    a.add_argument("--after", type=int, default=10)
    n = a.parse_args()
    try:
        print(f"share of present value after year {n.after}: {100 * share(n.growth, n.discount, n.fade, n.terminal, n.after):.1f}%")
    except ValueError as e:
        sys.exit(f"error: {e}")
