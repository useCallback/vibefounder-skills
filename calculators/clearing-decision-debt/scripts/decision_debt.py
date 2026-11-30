"""Rank open decisions by people blocked x calendar days and flag ownership gaps.

Usage: python decision_debt.py input.json
{"as_of": "2026-11-30",
 "decisions": [{"name": "Pricing", "raised": "2026-10-01", "people_blocked": 4,
                "owners": ["Ana"], "due": "2026-12-05", "decided": null}]}
"""
import json
import statistics
import sys
from datetime import date


def _d(v, where):
    try:
        return date.fromisoformat(v)
    except (TypeError, ValueError):
        raise ValueError(f"{where}: use YYYY-MM-DD, got {v!r}")


def analyse(data):
    as_of, openq, lags = _d(data.get("as_of"), "as_of"), [], []
    if not data.get("decisions"):
        raise ValueError("'decisions' is empty")
    for x in data["decisions"]:
        n = x.get("name") or "unnamed"
        raised = _d(x.get("raised"), f"{n} raised")
        if raised > as_of:
            raise ValueError(f"{n}: raised after as_of")
        if x.get("decided"):
            done = _d(x["decided"], f"{n} decided")
            if not raised <= done <= as_of:
                raise ValueError(f"{n}: decided must be between raised and as_of")
            lags.append((done - raised).days)
            continue
        blocked = x.get("people_blocked")
        if blocked is not None and (isinstance(blocked, bool) or not isinstance(blocked, (int, float)) or blocked < 0):
            raise ValueError(f"{n}: people_blocked must be a number >= 0 or null")
        owners, flags = x.get("owners") or [], []
        if len(owners) != 1:
            flags.append("no owner" if not owners else f"{len(owners)} owners")
        if not x.get("due"):
            flags.append("no date")
        elif _d(x["due"], f"{n} due") < as_of:
            flags.append("overdue")
        if blocked is None:
            flags.append("people blocked unknown")
        age = (as_of - raised).days
        openq.append({"name": n, "age_days": age,
                      "blocked_person_days": None if blocked is None else age * blocked, "flags": flags})
    openq.sort(key=lambda r: (-(r["blocked_person_days"] or 0), -r["age_days"]))
    return {"open": openq,
            "oldest_open": max(openq, key=lambda r: r["age_days"])["name"] if openq else None,
            "total_blocked_person_days": sum(r["blocked_person_days"] or 0 for r in openq),
            "median_lag_days_decided": statistics.median(lags) if lags else None}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as fh:
            print(json.dumps(analyse(json.load(fh)), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
