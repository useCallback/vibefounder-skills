#!/usr/bin/env python3
"""Gap between tax rounded per event and tax rounded once per invoice line. Standard library only.

Usage: python usage_tax.py input.json
{"lines": [{"name": "API calls", "unit_amount": "0.02", "events": 100000, "rate": "0.20"}]}   rate 0.20 means 20%
Rounding here is half up to 2 decimals. Local rules and currencies may differ: confirm.
"""
import json
import sys
from decimal import ROUND_HALF_UP, Decimal as D, InvalidOperation

CENT = D("0.01")


def simulate(d):
    out, gap = [], D(0)
    for x in d["lines"]:
        unit, n, rate = D(str(x["unit_amount"])), int(x["events"]), D(str(x["rate"]))
        if unit < 0 or n < 0 or not 0 <= rate < 1:
            raise ValueError("unit_amount and events must not be negative; rate is a fraction below 1")
        per_event = (unit * rate).quantize(CENT, ROUND_HALF_UP) * n
        invoice = (unit * n * rate).quantize(CENT, ROUND_HALF_UP)
        gap += invoice - per_event
        out.append({"name": x["name"], "base": str(unit * n), "tax_per_event_rounding": str(per_event),
                    "tax_invoice_rounding": str(invoice), "gap": str(invoice - per_event)})
    return {"lines": out, "total_gap": str(gap)}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(simulate(json.load(f)), indent=2))
    except (OSError, KeyError, ValueError, TypeError, InvalidOperation) as e:
        sys.exit(f"Input error: {e!r}")
