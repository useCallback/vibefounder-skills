#!/usr/bin/env python3
"""Cap table after post-money SAFEs convert in a priced round. Standard library only.

Usage: python dilution.py input.json
{
 "holders": {"Founder A": 4500000, "Founder B": 4500000},
 "unissued_pool": 0,
 "safes": [{"name": "Angel", "amount": 500000, "cap": 5000000, "discount": 0}],
 "round": {"investment": 2000000, "pre_money": 8000000, "post_pool_percent": 0}
}
SAFE fields: cap (post-money) and/or discount (0.20 = 20% off). Neither = converts at round price.
"mfn_cap": cap adopted through a most-favored-nation clause, if the holder elected one.
Any pool increase is included in the pre-money (the usual term); the round price falls accordingly.
Not modeled: pre-money SAFEs, notes with interest, pro rata, side letters, warrants.
"""
import json
import sys


def solve(data):
    holders = {k: float(v) for k, v in data["holders"].items()}
    pool0 = float(data.get("unissued_pool", 0))
    safes, rnd = data.get("safes", []), data["round"]
    inv, pre = float(rnd["investment"]), float(rnd["pre_money"])
    pool_pct = float(rnd.get("post_pool_percent", 0)) / 100
    base = sum(holders.values()) + pool0
    if base <= 0 or inv <= 0 or pre <= 0 or any(v < 0 for v in holders.values()):
        raise ValueError("shares, investment and pre_money must be positive")
    for s in safes:
        if float(s["amount"]) <= 0 or not 0 <= float(s.get("discount") or 0) < 1:
            raise ValueError(f"check amount/discount for SAFE {s.get('name')}")
        for key in ("cap", "mfn_cap"):
            if s.get(key) is not None and float(s[key]) <= 0:
                raise ValueError(f"{key} must be positive for SAFE {s.get('name')}")
    inv_frac = inv / (pre + inv)
    if pool_pct + inv_frac >= 1:
        raise ValueError("pool plus new investor would reach 100%")

    def caps(s):
        return [float(s[k]) for k in ("cap", "mfn_cap") if s.get(k) is not None]

    if sum(float(s["amount"]) / min(caps(s)) for s in safes if caps(s)) >= 1:
        raise ValueError("capped SAFEs alone claim 100% or more of the company")

    safe_sh = [0.0] * len(safes)
    pool_add = 0.0
    for _ in range(20000):
        cap_total = base + sum(safe_sh)              # company capitalization, before round shares and pool increase
        price = pre / (cap_total + pool_add)
        new_sh = []
        for s in safes:
            p = price * (1 - float(s.get("discount") or 0))
            if caps(s):
                p = min(p, min(caps(s)) / cap_total)
            new_sh.append(float(s["amount"]) / p)
        total = (base + sum(new_sh) + pool_add) / (1 - inv_frac)
        new_pool = max(0.0, pool_pct * total - pool0)
        if max([abs(a - b) for a, b in zip(new_sh, safe_sh)] + [abs(new_pool - pool_add)]) < 1e-7:
            safe_sh, pool_add = new_sh, new_pool
            break
        safe_sh, pool_add = new_sh, new_pool
        if total > 1e16:
            raise ValueError("no stable conversion: SAFEs are too large for this valuation")
    else:
        raise ValueError("conversion did not converge; check inputs")

    cap_total = base + sum(safe_sh)
    price = pre / (cap_total + pool_add)
    inv_sh = inv / price
    total = cap_total + pool_add + inv_sh
    rows = [(k, v, v / base) for k, v in holders.items()]
    table = [{"holder": k, "shares": round(v), "before_pct": round(100 * b, 4), "after_pct": round(100 * v / total, 4)} for k, v, b in rows]
    table += [{"holder": "SAFE: " + str(s.get("name", i + 1)), "shares": round(sh), "before_pct": 0.0,
               "after_pct": round(100 * sh / total, 4), "effective_price": round(float(s["amount"]) / sh, 6)}
              for i, (s, sh) in enumerate(zip(safes, safe_sh))]
    table.append({"holder": "Unissued pool", "shares": round(pool0 + pool_add), "before_pct": round(100 * pool0 / base, 4),
                  "after_pct": round(100 * (pool0 + pool_add) / total, 4)})
    table.append({"holder": "New investor", "shares": round(inv_sh), "before_pct": 0.0, "after_pct": round(100 * inv_sh / total, 4)})
    check = sum(holders.values()) + sum(safe_sh) + pool0 + pool_add + inv_sh
    assert abs(check / total - 1) < 1e-9 and abs(total * price - pre - inv) < 1e-3 * (pre + inv)
    return {"price_per_share": round(price, 6), "post_money": pre + inv, "total_shares": round(total),
            "safe_ownership_before_new_money_pct": round(100 * sum(safe_sh) / cap_total, 4), "cap_table": table}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(solve(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError) as e:
        sys.exit(f"Input error: {e}")
