#!/usr/bin/env python3
"""General validity end and change-notice dates for Forms W-8BEN and W-8BEN-E. Standard library only.

Usage: python w8_dates.py SIGNED_DATE [--change CHANGE_DATE]     (dates are YYYY-MM-DD)
Rule: valid from signature to the last day of the third following calendar year, unless a change in
circumstances makes the form incorrect; notice is due within 30 days of the change. Some forms last longer.
Source: https://www.irs.gov/instructions/iw8ben and /iw8bene (checked 2026-11-30).
"""
import argparse
import json
import sys
from datetime import date, timedelta


def dates(signed, change=None):
    signed = date.fromisoformat(signed)
    out = {"signed": signed.isoformat(), "general_validity_ends": date(signed.year + 3, 12, 31).isoformat()}
    if change:
        change = date.fromisoformat(change)
        if change < signed:
            raise ValueError("change date is before the signature date")
        out["change_notice_by"] = (change + timedelta(days=30)).isoformat()
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("signed")
    p.add_argument("--change")
    a = p.parse_args()
    try:
        print(json.dumps(dates(a.signed, a.change), indent=2))
    except ValueError as e:
        sys.exit(f"Input error: {e}")
