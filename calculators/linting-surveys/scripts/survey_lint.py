#!/usr/bin/env python3
"""Flag common survey-writing faults (English patterns). Standard library only.

Usage: python survey_lint.py survey.json
JSON: {"questions": [{"text": "...", "type": "single|multi|scale|open", "options": ["..."]}]}
A flag is a prompt to look, not proof of a fault.
"""
import json
import re
import sys

VAGUE = re.compile(r"\b(often|regularly|frequently|sometimes|usually|rarely|occasionally)\b", re.I)
LEAD = re.compile(r"\b(don't you|do you agree|wouldn't you|how much do you (love|like)|obviously|surely|great|amazing|excellent)\b", re.I)
AGREE = re.compile(r"\b(strongly )?(dis)?agree\b", re.I)
PAIRED = re.compile(r"\b(and|or)\b|/", re.I)
OUT = re.compile(r"(unsure|not sure|don't know|other|none|prefer not|not applicable|n/a)", re.I)
RANGE = re.compile(r"^\s*(\d+)\s*(?:-|to|\u2013)\s*(\d+)\b", re.I)


def lint(survey):
    qs = survey.get("questions") if isinstance(survey, dict) else None
    if not isinstance(qs, list) or not qs:
        raise ValueError('expected {"questions": [...]} with at least one question')
    found, opens = [], []
    for i, q in enumerate(qs, 1):
        if not isinstance(q, dict) or not isinstance(q.get("text"), str) or not q["text"].strip():
            raise ValueError(f"question {i}: needs a non-empty text")
        text, typ, opts = q["text"], q.get("type", "single"), q.get("options", [])
        if typ not in ("single", "multi", "scale", "open"):
            raise ValueError(f"question {i}: type must be single, multi, scale or open")
        if not isinstance(opts, list) or not all(isinstance(o, str) for o in opts):
            raise ValueError(f"question {i}: options must be a list of text")

        def add(code, msg):
            found.append((i, code, msg))
        if PAIRED.search(text):
            add("double", "may ask two things at once")
        if VAGUE.search(text) or any(VAGUE.search(o) for o in opts):
            add("vague", "vague frequency word; use counts or a time period")
        if LEAD.search(text):
            add("leading", "leading or loaded wording")
        if AGREE.search(text) or any(AGREE.search(o) for o in opts):
            add("agree", "agree/disagree scale; use an item-specific scale")
        if typ == "open":
            opens.append(i)
            continue
        if typ in ("single", "multi"):
            if len(opts) < 2:
                add("options", "fewer than two options")
            elif not any(OUT.search(o) for o in opts):
                add("no-exit", "no unsure, other or none option")
        rng = [(int(m[1]), int(m[2])) for m in (RANGE.match(o) for o in opts) if m]
        for (a, b), (c, d) in ((x, y) for k, x in enumerate(rng) for y in rng[k + 1:]):
            if max(a, c) <= min(b, d):
                add("overlap", f"ranges {a}-{b} and {c}-{d} overlap")
    if len(opens) > 1:
        found.append((0, "open-count", f"{len(opens)} open questions; keep one"))
    if opens and opens[0] != len(qs):
        found.append((opens[0], "open-order", "put the open question last"))
    return found


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            res = lint(json.load(f))
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
    for i, code, msg in res:
        print(f"{'survey' if not i else f'Q{i}'} [{code}] {msg}")
    print(f"{len(res)} flags. Check each by hand; the tool misses meaning.")
