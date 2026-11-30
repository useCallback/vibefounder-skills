#!/usr/bin/env python3
"""Match contributors to signed IP assignments and stock records to the cap table. Standard library only.

Usage: python reconcile.py input.json
{"authorized": 10000000, "reserved_pool": 1000000,
 "holders": [{"name": "A", "issued": 4000000, "vested": 1000000, "repurchased": 0, "repurchase_paid": null,
              "agreement_signed": true, "purchase_paid": true, "board_approved": true}],
 "cap_table": {"A": 4000000},
 "contributors": [{"name": "Dev 1", "work": "code", "assignment_signed": true}]}
true/false/null: null means unknown. Single share class only. Severity is for counsel to set.
"""
import json
import sys


def reconcile(d):
    issues, outstanding = [], {}

    def add(who, what):
        issues.append({"who": who, "issue": what})

    for h in d["holders"]:
        n, issued, back, vested = h["name"], int(h["issued"]), int(h.get("repurchased") or 0), int(h.get("vested") or 0)
        if n in outstanding:
            raise ValueError(f"holder {n} listed twice; combine or rename")
        if min(issued, back, vested) < 0:
            raise ValueError(f"{n}: share counts cannot be negative")
        outstanding[n] = issued - back
        if back > issued:
            add(n, "repurchased more than issued")
        if vested > issued:
            add(n, "vested more than issued")
        if back and vested > issued - back:
            add(n, "repurchase may include vested shares; check the agreement")
        if back and h.get("repurchase_paid") is not True:
            add(n, "repurchase payment not proven")
        for k, label in (("agreement_signed", "stock agreement signature"), ("purchase_paid", "share purchase payment"),
                         ("board_approved", "board approval")):
            if h.get(k) is not True:
                add(n, f"{label} {'missing' if h.get(k) is False else 'not proven'}")
    cap = {k: int(v) for k, v in d["cap_table"].items()}
    for n in sorted(set(cap) | set(outstanding)):
        if cap.get(n, 0) != outstanding.get(n, 0):
            add(n, f"cap table {cap.get(n, 0)} but records {outstanding.get(n, 0)}")
    used = sum(outstanding.values()) + int(d.get("reserved_pool") or 0)
    if used > int(d["authorized"]):
        add("company", f"outstanding plus reserved {used} exceeds authorized {d['authorized']}")
    for c in d.get("contributors", []):
        if c.get("assignment_signed") is not True:
            state = "missing" if c.get("assignment_signed") is False else "not proven"
            add(c["name"], f"IP assignment {state} ({c.get('work', 'work not described')})")
    return {"outstanding_total": sum(outstanding.values()), "authorized_left": int(d["authorized"]) - used, "issues": issues}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(reconcile(json.load(f)), indent=2))
    except (OSError, KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e!r}")
