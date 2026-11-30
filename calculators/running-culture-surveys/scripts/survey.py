#!/usr/bin/env python3
"""Employee survey summary that hides small groups. Standard library only.

Usage: python survey.py input.json
{"min_group": 5, "responses": [{"segment": "eng", "recommend": 9, "here_in_12_months": true}]}
recommend is 0 to 10. here_in_12_months is true, false or null (unsure). min_group is at least 5.
Small segments are hidden. More segments are hidden when needed, so a hidden group cannot be
worked out by subtracting the others from the total. Do not put names or comments in the input.
"""
import json
import sys


def summary(rows):
    n = len(rows)
    pro, det = sum(r["recommend"] >= 9 for r in rows), sum(r["recommend"] <= 6 for r in rows)
    return {"responses": n, "enps": round(100 * (pro - det) / n, 1),
            "plan_to_stay_pct": round(100 * sum(r["here_in_12_months"] is True for r in rows) / n, 1),
            "unsure_pct": round(100 * sum(r["here_in_12_months"] is None for r in rows) / n, 1)}


def run(d):
    low = d.get("min_group", 5)
    if type(low) is not int or low < 5:
        raise ValueError("min_group must be a whole number of at least 5")
    groups = {}
    for r in d["responses"]:
        if set(r) != {"segment", "recommend", "here_in_12_months"}:
            raise ValueError("each response needs exactly segment, recommend and here_in_12_months")
        if type(r["recommend"]) is not int or not 0 <= r["recommend"] <= 10:
            raise ValueError("recommend must be a whole number from 0 to 10")
        if not any(r["here_in_12_months"] is x for x in (True, False, None)):
            raise ValueError("here_in_12_months must be true, false or null")
        groups.setdefault(r["segment"], []).append(r)
    if len(d["responses"]) < low:
        raise ValueError(f"fewer than {low} responses; do not report scores")
    hidden = {k for k, v in groups.items() if len(v) < low}
    while hidden and len(hidden) < len(groups) and (len(hidden) == 1 or sum(len(groups[k]) for k in hidden) < low):
        hidden.add(min((k for k in groups if k not in hidden), key=lambda k: (len(groups[k]), k)))
    return {"company": summary(d["responses"]),
            "segments": {k: summary(v) for k, v in sorted(groups.items()) if k not in hidden},
            "hidden_segments": sorted(hidden), "note": "Use the same segments each time. Validate predictions on your own later attrition."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError, AttributeError) as e:
        sys.exit(f"Input error: {e!r}")
