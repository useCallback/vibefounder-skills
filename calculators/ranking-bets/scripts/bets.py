"""Rank bets with potential first, show value ranges, and check what a failure costs.

Usage: python bets.py input.json
{"period_burn": 600000, "cash": 2000000,
 "bets": [{"name": "A", "potential": 9, "care": 7, "advantage": 5,
           "payoff": [5000000, 100000000], "probability": [0.02, 0.1], "cost": 60000}]}
period_burn = burn for the whole plan period (3-6 months); scores are 0-10;
payoff and probability are [low, high]; cost = cost of a failure, same currency.
Gate (after Khosla): cost <= 20% of burn and payoff >= 10 x cost.
"range" = only the high payoff passes. probability is not part of the gate.
"""
import itertools
import json
import sys


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _pair(v, where, hi=None):
    if not isinstance(v, list) or len(v) != 2 or not all(_num(a) for a in v):
        raise ValueError(f"{where}: give [low, high]")
    if not 0 <= v[0] <= v[1] or (hi is not None and v[1] > hi):
        raise ValueError(f"{where}: need 0 <= low <= high" + (f" <= {hi}" if hi else ""))
    return v


def rank(data):
    burn, cash, out = data.get("period_burn"), data.get("cash"), []
    if not data.get("bets"):
        raise ValueError("'bets' is empty")
    if not _num(burn) or burn <= 0:
        raise ValueError("'period_burn' must be > 0")
    for b in data["bets"]:
        n = b.get("name") or "unnamed"
        for k in ("potential", "care", "advantage"):
            if not _num(b.get(k)) or not 0 <= b[k] <= 10:
                raise ValueError(f"{n}: {k} must be 0-10")
        pay, pr, cost = _pair(b.get("payoff"), f"{n} payoff"), _pair(b.get("probability"), f"{n} probability", 1), b.get("cost")
        if not _num(cost) or cost <= 0:
            raise ValueError(f"{n}: cost must be > 0")
        share, flags = cost / burn, []
        if share > 0.2:
            flags.append("failure costs more than 20% of period burn")
        ruin = cash is not None and cost >= cash
        if ruin:
            flags.append("RUIN: failure uses all cash")
        up = "pass" if pay[0] >= 10 * cost else "range" if pay[1] >= 10 * cost else "fail"
        if up != "pass":
            flags.append("10x upside only at the high estimate" if up == "range" else "upside below 10x cost")
        out.append({"name": n, "potential": b["potential"], "care": b["care"], "advantage": b["advantage"],
                    "probability": pr, "expected_value_range": [round(pay[0] * pr[0], 2), round(pay[1] * pr[1], 2)],
                    "cost_pct_of_burn": round(100 * share, 1),
                    "gate": "fail" if share > 0.2 or ruin or up == "fail" else up, "flags": flags})
    out.sort(key=lambda r: (-r["potential"], -r["expected_value_range"][1]))
    tied = [[a["name"], b["name"]] for a, b in itertools.combinations(out, 2)
            if a["expected_value_range"][0] <= b["expected_value_range"][1]
            and b["expected_value_range"][0] <= a["expected_value_range"][1]]
    return {"ranked_by_potential": out, "value_ranges_overlap": tied}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as fh:
            print(json.dumps(rank(json.load(fh)), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
