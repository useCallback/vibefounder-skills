#!/usr/bin/env python3
"""Lint a job post: sell share, requirements, trade-offs, vague and risky wording. Standard library only.

Usage: python lint_post.py post.json
{"sections": [{"type": "sell", "text": "..."}, {"type": "role", "text": "..."},
              {"type": "requirements", "items": ["..."]}, {"type": "tradeoffs", "items": ["..."]},
              {"type": "conditions", "text": "pay range, location, hours"}, {"type": "process", "text": "..."}]}
Every section has text, items, or both. Wording flags are prompts for a human to review, not legal findings.
"""
import json
import re
import sys

TYPES = {"sell", "role", "requirements", "tradeoffs", "conditions", "process"}
VAGUE = ["fast-paced environment", "wear many hats", "team player", "self-starter", "passionate about",
         "competitive salary", "dynamic team", "world-class", "best-in-class", "integrity", "innovative"]
RISKY = {r"\byoung\b|\byouthful\b|\bdigital native\b|\brecent grad(uate)?s?\b|\bunder \d\d\b": "age",
         r"\bnative (english )?speaker\b|\bmother tongue\b|\bno accent\b": "language: state the level the work needs",
         r"\b(citizens?|nationals?) only\b|\bcitizenship required\b": "citizenship: confirm a legal reason with counsel",
         r"\b(he|his|salesman|salesmen|chairman|guys)\b": "gendered wording",
         r"\bable[- ]bodied\b|\bphysically fit\b": "disability: name the actual task",
         r"\b(single|unmarried|no (kids|children)|no family commitments)\b": "family status: if meant that way, state hours instead",
         r"\bculture fit\b|\bcultural fit\b": "culture fit: name the behavior",
         r"\brock ?star\b|\bninja\b": "slang that says nothing about the work"}


def run(d):
    if not d.get("sections"):
        raise ValueError("sections must list at least one section")
    words, items, full = {}, {}, []
    for s in d["sections"]:
        if s["type"] not in TYPES:
            raise ValueError(f"unknown section type {s['type']}; use one of {sorted(TYPES)}")
        its = s.get("items", [])
        if not isinstance(its, list) or not isinstance(s.get("text", ""), str):
            raise ValueError("items must be a list and text a string")
        text = " ".join([s.get("text", "")] + its).strip()
        if not text:
            raise ValueError(f"section {s['type']} is empty")
        full.append(text)
        words[s["type"]] = words.get(s["type"], 0) + len(text.split())
        items[s["type"]] = items.get(s["type"], 0) + len(its)
    body, total = "\n".join(full), sum(words.values())
    share = 100 * words.get("sell", 0) / total
    issues = []
    if share < 30:
        issues.append("sell section is under 30% of the words")
    if items.get("requirements", 0) == 0:
        issues.append("list requirements as items")
    if items.get("requirements", 0) > 6:
        issues.append("more than 6 requirements (house rule)")
    if items.get("tradeoffs", 0) < 1:
        issues.append("no explicit trade-off")
    if "conditions" not in words:
        issues.append("no conditions section (pay, place, hours)")
    low = body.lower()
    return {"words": total, "sell_share_pct": round(share, 1), "requirements": items.get("requirements", 0),
            "tradeoffs": items.get("tradeoffs", 0), "issues": issues,
            "vague_phrases": [p for p in VAGUE if p in low],
            "review_wording": [{"text": m.group(0), "why": why} for rx, why in RISKY.items()
                               for m in re.finditer(rx, body, re.I)]}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError, AttributeError) as e:
        sys.exit(f"Input error: {e!r}")
