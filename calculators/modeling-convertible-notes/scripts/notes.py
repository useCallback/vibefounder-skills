#!/usr/bin/env python3
"""Convertible note scenarios: priced round, sale, maturity. Standard library only.

Usage: python notes.py input.json
{
 "fully_diluted_shares": 10000000,
 "notes": [{"name": "Angel", "principal": 500000, "rate": 0.05, "issued": "2026-01-01", "maturity": "2028-01-01",
            "cap": 5000000, "discount": 0.2, "sale_multiple": 1.0}],
 "cap_includes_notes": false, "pre_money_includes_notes": false,
 "rounds": [{"name": "base", "date": "2027-01-01", "pre_money": 8000000, "investment": 2000000}],
 "sales": [{"name": "low sale", "date": "2027-06-01", "price": 3000000}],
 "cash_at_maturity": 200000
}
Simple interest, actual days / 365. The note's own text sets day count, capitalization and which price applies.
cap_includes_notes: whether the cap price divides by shares that include note shares.
pre_money_includes_notes: whether the new investor's price treats note shares as already in the pre-money.
A sale compares repayment x sale_multiple with conversion of all notes at their caps. Sale price is after other debt.
Not modeled: SAFEs, pool increase, preferred stock, warrants, security, compounding. Model SAFEs with modeling-dilution.
"""
import json
import math
import sys
from datetime import date


def num(d, key, lo=0.0, hi=math.inf, default=None, open_lo=False):
    v = d.get(key, default)
    if v is None:
        raise ValueError(f"{key} is missing")
    v = float(v)
    if not math.isfinite(v) or v < lo or v > hi or (open_lo and v == lo):
        raise ValueError(f"{key} is out of range: {v}")
    return v


def accrued(n, day):
    issued = date.fromisoformat(n["issued"])
    if day < issued:
        raise ValueError(f"date is before note {n.get('name')} was issued")
    return num(n, "principal", open_lo=True) * (1 + num(n, "rate", 0, 1, 0) * (day - issued).days / 365)


def convert(d, owed, round_price):
    """round_price(note_shares) -> price, or None when there is no round. Returns (shares, price, basis) per note."""
    fd, notes = num(d, "fully_diluted_shares", open_lo=True), d["notes"]
    shares = [0.0] * len(notes)
    for _ in range(20000):
        total = sum(shares)
        rp = round_price(total) if round_price else None
        res = []
        for n, o in zip(notes, owed):
            opts = []
            if n.get("cap") is not None:
                opts.append((num(n, "cap", open_lo=True) / (fd + (total if d.get("cap_includes_notes") else 0)), "cap"))
            if rp is not None:
                disc = num(n, "discount", 0, 0.99, 0)
                opts.append((rp * (1 - disc), "discount" if disc else "round price"))
            p, basis = min(opts)
            res.append((o / p, p, basis))
        new = [r[0] for r in res]
        if max(abs(a - b) for a, b in zip(new, shares)) < 1e-6:
            return res
        if sum(new) > fd * 1000:
            break
        shares = new
    raise ValueError("no stable conversion: notes are too large for these terms")


def run(d):
    fd, notes = num(d, "fully_diluted_shares", open_lo=True), d["notes"]
    if not notes:
        raise ValueError("give at least one note")
    inside = bool(d.get("pre_money_includes_notes"))
    out = {"rounds": [], "sales": [], "maturity": []}
    for r in d.get("rounds", []):
        day, pre, inv = date.fromisoformat(r["date"]), num(r, "pre_money", open_lo=True), num(r, "investment", open_lo=True)
        owed = [accrued(n, day) for n in notes]
        res = convert(d, owed, lambda s: pre / (fd + (s if inside else 0)))
        note_sh = sum(x[0] for x in res)
        price = pre / (fd + (note_sh if inside else 0))
        new_sh = inv / price
        total = fd + note_sh + new_sh
        out["rounds"].append({"name": r.get("name"), "round_price": round(price, 6), "existing_pct": round(100 * fd / total, 4),
                              "new_investor_pct": round(100 * new_sh / total, 4),
                              "notes": [{"name": n.get("name"), "owed": round(o, 2), "price": round(x[1], 6), "basis": x[2],
                                         "shares": round(x[0]), "pct": round(100 * x[0] / total, 4)} for n, o, x in zip(notes, owed, res)]})
    for s in d.get("sales", []):
        day, price = date.fromisoformat(s["date"]), num(s, "price", open_lo=True)
        owed = [accrued(n, day) for n in notes]
        repay = sum(o * num(n, "sale_multiple", 0, 10, 1) for o, n in zip(owed, notes))
        row = {"name": s.get("name"), "repay_notes": round(min(repay, price), 2), "left_if_repaid": round(max(0.0, price - repay), 2),
               "shortfall_if_repaid": round(max(0.0, repay - price), 2)}
        if all(n.get("cap") is not None for n in notes):
            sh = sum(x[0] for x in convert(d, owed, None))
            row["notes_if_all_convert_at_cap"] = round(price * sh / (fd + sh), 2)
            row["left_if_all_convert"] = round(price * fd / (fd + sh), 2)
            row["holders_as_a_group_would_prefer"] = "convert" if row["notes_if_all_convert_at_cap"] > row["repay_notes"] else "repayment"
        out["sales"].append(row)
    cash = num(d, "cash_at_maturity", default=0)
    for n in notes:
        if n.get("maturity"):
            owed = accrued(n, date.fromisoformat(n["maturity"]))
            row = {"name": n.get("name"), "maturity": n["maturity"], "owed": round(owed, 2), "cash_covers_it_alone": cash >= owed}
            if n.get("cap") is not None and not d.get("cap_includes_notes"):
                row["shares_if_converted_at_cap"] = round(owed * fd / num(n, "cap", open_lo=True))
            out["maturity"].append(row)
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError) as e:
        sys.exit(f"Input error: {type(e).__name__}: {e}")
