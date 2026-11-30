#!/usr/bin/env python3
"""Organize a related-party ledger for a Form 5472 preparer. Standard library only. Not a return.

Usage: python ledger_5472.py input.json
{"entity_type": "c_corp" or "foreign_owned_us_de", "tax_year": ["2026-01-01", "2026-12-31"],
 "rows": [{"date": "2026-03-02", "party": "Founder A", "party_foreign": true, "kind": "monetary", "category": "services",
           "direction": "paid", "amount": "1000", "currency": "EUR", "usd_per_unit": "1.10", "evidence": "invoice-7.pdf"}],
 "loans": [{"party": "Founder A", "direction": "borrowed", "monthly_usd": ["0", "5000"]}
           or {"party": "Founder A", "direction": "borrowed", "beginning_usd": "0", "ending_usd": "5000"}]}
kind: monetary | nonmonetary | less_than_full | de_other (formation, contribution, distribution)
Source: https://www.irs.gov/instructions/i5472 (Rev. 12/2024, checked 2026-11-30). Never put SSN, passport or bank numbers here.
"""
import json
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal as D, InvalidOperation

KINDS = {"monetary": "Part IV", "nonmonetary": "Part VI", "less_than_full": "Part VI", "de_other": "Part V"}
CENT, SMALL = D("0.01"), D(50000)


def build(d):
    ent = d["entity_type"]
    if ent not in ("c_corp", "foreign_owned_us_de"):
        raise ValueError("entity_type must be c_corp or foreign_owned_us_de")
    start, end = (date.fromisoformat(x) for x in d["tax_year"])
    if end < start:
        raise ValueError("tax_year end is before its start")
    totals, flags, parties, foreign = defaultdict(D), [], set(), {}
    for i, r in enumerate(d.get("rows", []), 1):
        kind, direction, when = r["kind"], r["direction"], date.fromisoformat(r["date"])
        if kind not in KINDS:
            raise ValueError(f"row {i}: kind must be one of {sorted(KINDS)}")
        if direction not in ("paid", "received"):
            raise ValueError(f"row {i}: direction must be paid or received")
        if not start <= when <= end:
            flags.append(f"row {i}: outside the tax year, not totalled")
            continue
        party = r["party"]
        if r.get("party_foreign") is None:
            flags.append(f"row {i}: is {party} a foreign person? unknown")
        if party in foreign and foreign[party] != r.get("party_foreign"):
            flags.append(f"row {i}: {party} has conflicting foreign/US status")
        foreign[party] = r.get("party_foreign")
        if not r.get("evidence"):
            flags.append(f"row {i}: no evidence document")
        parties.add(party)
        if kind == "de_other" and ent == "c_corp":
            flags.append(f"row {i}: Part V is only for a foreign-owned US DE; ask the preparer where this belongs")
        rate, amount = r.get("usd_per_unit"), r.get("amount")
        if r.get("currency", "USD") == "USD":
            rate = 1
        if amount is None or rate is None:
            flags.append(f"row {i}: missing amount, value or exchange rate, not totalled")
            continue
        usd = D(str(amount)) * D(str(rate))
        if usd < 0:
            raise ValueError(f"row {i}: use a positive amount with a direction")
        totals[party, KINDS[kind], r["category"], direction] += usd
    loans = []
    for i, x in enumerate(d.get("loans", []), 1):
        if x["direction"] not in ("borrowed", "loaned"):
            raise ValueError(f"loan {i}: direction must be borrowed or loaned")
        parties.add(x["party"])
        item = {"party": x["party"], "direction": x["direction"]}
        if "monthly_usd" in x:
            m = [D(str(v)) for v in x["monthly_usd"]]
            if not 1 <= len(m) <= 12:
                raise ValueError(f"loan {i}: give 1 to 12 monthly balances")
            item.update(method="monthly average", months=len(m), average_usd=str((sum(m) / len(m)).quantize(CENT)))
        else:
            item.update(method="outstanding balance", beginning_usd=str(D(str(x["beginning_usd"]))),
                        ending_usd=str(D(str(x["ending_usd"]))))
        loans.append(item)
    return {"lines": [{"party": p, "form_part": part, "category": c, "direction": di, "usd": str(v.quantize(CENT)),
                       "at_or_below_50000": v <= SMALL} for (p, part, c, di), v in sorted(totals.items())],
            "loans": loans, "parties_with_activity": sorted(parties),
            "separate_forms_to_discuss": len(parties), "us_parties": sorted(p for p, v in foreign.items() if v is False),
            "flags": flags, "note": "Worksheet totals, not form line values. Preparer assigns lines."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(build(json.load(f)), indent=2))
    except (OSError, KeyError, ValueError, TypeError, InvalidOperation) as e:
        sys.exit(f"Input error: {e!r}")
