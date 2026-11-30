#!/usr/bin/env python3
"""Work backwards from a signature date through dependent steps. Standard library only, no network.

Usage: python close_plan.py plan.json
{"today": "2026-12-01", "signature": "2027-03-01",
 "steps": [{"name": "security", "days": 21, "owner": "Ana", "after": []},
           {"name": "redlines", "days": 14, "owner": "Raj", "after": ["security"]}]}
"after" lists steps that must end first; steps with no shared dependency run in parallel.
"days" are calendar days. A step of N days started on day D ends on D + N.
"""
import json
import sys
from datetime import date, timedelta


def schedule(d):
    if not isinstance(d, dict):
        raise ValueError("top level must be an object")
    try:
        today, sign = date.fromisoformat(d["today"]), date.fromisoformat(d["signature"])
        steps = {s["name"]: s for s in d["steps"]}
    except (KeyError, TypeError) as e:
        raise ValueError(f"missing or wrong field: {e}") from None
    if not steps or len(steps) != len(d["steps"]):
        raise ValueError("need at least one step and unique names")
    for s in steps.values():
        n = s.get("days")
        if isinstance(n, bool) or not isinstance(n, int) or not 0 <= n <= 3650:
            raise ValueError(f"{s['name']}: days must be a whole number from 0 to 3650")
        if not isinstance(s.get("after", []), list):
            raise ValueError(f"{s['name']}: after must be a list")
        for a in s.get("after", []):
            if a not in steps:
                raise ValueError(f"{s['name']}: unknown step in after: {a}")
    order, left = [], dict(steps)
    while left:
        ready = [n for n, s in left.items() if all(a in order for a in s.get("after", []))]
        if not ready:
            raise ValueError("steps depend on each other in a circle: " + ", ".join(left))
        order += ready
        for n in ready:
            del left[n]
    early_end, late_start, late_end = {}, {}, {}
    for n in order:
        start = max([early_end[a] for a in steps[n].get("after", [])], default=today)
        early_end[n] = start + timedelta(days=steps[n]["days"])
    for n in reversed(order):
        late_end[n] = min([late_start[m] for m in order if n in steps[m].get("after", [])], default=sign)
        late_start[n] = late_end[n] - timedelta(days=steps[n]["days"])
    rows = []
    for n in order:
        start = early_end[n] - timedelta(days=steps[n]["days"])
        rows.append({"step": n, "owner": steps[n].get("owner") or "NO OWNER", "start_by": str(late_start[n]),
                     "finish_by": str(late_end[n]), "slack_days": (late_start[n] - start).days})
    finish = max(early_end.values())
    tight = min(r["slack_days"] for r in rows)
    return {"earliest_signature": str(finish), "feasible": finish <= sign,
            "days_short": max(0, (finish - sign).days),
            "critical_steps": [r["step"] for r in rows if r["slack_days"] == tight], "steps": rows}


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            print(json.dumps(schedule(json.load(f)), indent=2))
    except (OSError, ValueError, OverflowError) as e:
        sys.exit(f"Input error: {e}")
