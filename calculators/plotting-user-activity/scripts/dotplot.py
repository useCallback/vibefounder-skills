#!/usr/bin/env python3
"""User x day dot plot from a value-event log. Standard library only.

Usage: python dotplot.py events.csv [--event NAME ...] [--end YYYY-MM-DD] [--days 28] [--seats seats.csv] [--show-ids]
events.csv columns: user_id,date  (optional: event, account)   dates as YYYY-MM-DD
seats.csv columns:  account,seats  (seats bought)
Grid: @ first value day, # later value day, . quiet day, blank before first day. User ids are masked unless --show-ids.
"""
import argparse
import csv
import sys
from collections import defaultdict
from datetime import date, timedelta


def summarize(rows, end):
    """rows: (user, date, account). Returns per-user stats up to and including end, sorted by first day."""
    days, acct = defaultdict(set), {}
    for u, d, a in rows:
        if d <= end:
            days[u].add(d)
            acct[u] = a or acct.get(u, "")
    out = []
    for u, ds in days.items():
        first, last = min(ds), max(ds)
        age = (end - first).days + 1
        out.append({"user": u, "account": acct[u], "first": first, "last": last, "age_days": age, "active_days": len(ds),
                    "days_per_week": len(ds) / age * 7, "quiet_days": (end - last).days, "days": ds})
    return sorted(out, key=lambda x: (x["first"], x["user"]))


def one_and_done(stats, min_age=7):
    """(users with exactly one value day, users) among users observed at least min_age days."""
    old = [s for s in stats if s["age_days"] >= min_age]
    return sum(s["active_days"] == 1 for s in old), len(old)


def accounts(stats, seats, end, window=28):
    """Per account: users ever active, seats bought, users active in the window, best user's value days per week."""
    by = defaultdict(list)
    for s in stats:
        by[s["account"]].append(s)
    start, out = end - timedelta(days=window - 1), []
    for a in sorted(set(by) | set(seats)):
        us, best, live = by.get(a, []), 0.0, 0
        for s in us:
            n = sum(d >= start for d in s["days"])
            live += n > 0
            best = max(best, n / min(window, s["age_days"]) * 7)
        out.append({"account": a, "ever_active": len(us), "seats": seats.get(a), "active_window": live, "best_days_per_week": best})
    return out


def grid(stats, end, days, show_ids=False):
    start, lines = end - timedelta(days=days - 1), []
    for i, s in enumerate(stats, 1):
        row = ""
        for k in range(days):
            d = start + timedelta(days=k)
            row += "@" if d == s["first"] else "#" if d in s["days"] else " " if d < s["first"] else "."
        name = s["user"] if show_ids else f"U{i:04d}"
        lines.append(f"{name[:12]:<12} |{row}| {s['days_per_week']:.1f}/wk quiet {s['quiet_days']}d")
    return lines


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv"); p.add_argument("--event", nargs="*"); p.add_argument("--end"); p.add_argument("--days", type=int, default=28)
    p.add_argument("--seats"); p.add_argument("--show-ids", action="store_true")
    a = p.parse_args()
    try:
        rows, seats = [], {}
        with open(a.csv, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                if a.event and r["event"] not in a.event:
                    continue
                rows.append((r["user_id"], date.fromisoformat(r["date"][:10]), r.get("account") or ""))
        if not rows:
            raise ValueError("no matching rows")
        end = date.fromisoformat(a.end) if a.end else max(r[1] for r in rows)
        if a.seats:
            with open(a.seats, encoding="utf-8-sig", newline="") as f:
                seats = {r["account"]: int(r["seats"]) for r in csv.DictReader(f)}
        if a.days < 1:
            raise ValueError("--days must be at least 1")
    except (OSError, KeyError, ValueError) as e:
        sys.exit(f"Input error: {e}")
    stats = summarize(rows, end)
    print(f"{end - timedelta(days=a.days - 1)} to {end}; {len(stats)} users")
    print("\n".join(grid(stats, end, a.days, a.show_ids)))
    x, n = one_and_done(stats)
    print(f"\none value day only: {x}/{n} users observed 7+ days" + (f" = {x / n:.0%}" if n else ""))
    if seats or any(s["account"] for s in stats):
        print("\naccount: ever active / seats | active last 28d | most active user, days per week")
        for r in accounts(stats, seats, end):
            print(f"  {r['account'] or '(none)'}: {r['ever_active']}/{'?' if r['seats'] is None else r['seats']} | {r['active_window']} | {r['best_days_per_week']:.1f}")


if __name__ == "__main__":
    main()
