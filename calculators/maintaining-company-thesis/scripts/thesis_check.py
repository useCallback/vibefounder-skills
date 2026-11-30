#!/usr/bin/env python3
"""Find stale and falling beliefs in a thesis ledger. Standard library only.

Usage: python thesis_check.py ledger.json
{"as_of": "2026-12-01", "stale_days": 45,
 "bullets": [{"id": "B1", "text": "Clinics pay per claim", "key": true,
              "history": [{"date": "2026-09-01", "confidence": 60, "evidence": "3 paid pilots"}]}]}
confidence is 0-100. "falling" means the last three updates each went down. stale_days default 45 is a house rule.
"""
import json
import sys
from datetime import date


def run(d):
    now, limit = date.fromisoformat(d["as_of"]), int(d.get("stale_days", 45))
    out, alerts = [], []
    for b in d["bullets"]:
        h = sorted(((date.fromisoformat(x["date"]), x["confidence"], x.get("evidence", "")) for x in b.get("history", [])), key=lambda x: x[0])
        if any(not 0 <= c <= 100 for _, c, _ in h):
            raise ValueError(f"{b['id']}: confidence must be 0-100")
        if h and h[-1][0] > now:
            raise ValueError(f"{b['id']}: history is dated after as_of")
        c = [x[1] for x in h]
        falling = len(c) >= 4 and all(y < x for x, y in zip(c[-4:], c[-3:]))
        age = (now - h[-1][0]).days if h else None
        state = "UNTESTED" if not h else "FALLING" if falling else "STALE" if age > limit else "OK"
        row = {"id": b["id"], "key": bool(b.get("key")), "confidence": c[-1] if c else None, "days_since_test": age, "state": state,
               "updates_without_evidence": sum(1 for x in h if not str(x[2]).strip())}
        out.append(row)
        if row["key"] and state != "OK":
            alerts.append(f"{b['id']}: {state}" + (" - treat as falling" if state == "STALE" else ""))
    if not out:
        raise ValueError("no bullets")
    return {"bullets": out, "key_alerts": alerts, "open_pivot_review": any(r["key"] and r["state"] == "FALLING" for r in out)}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except KeyError as e:
        sys.exit(f"error: missing {e}")
    except (OSError, ValueError, TypeError) as e:
        sys.exit(f"error: {e}")
