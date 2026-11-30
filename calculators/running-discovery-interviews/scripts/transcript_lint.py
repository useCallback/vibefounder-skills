#!/usr/bin/env python3
"""Flag leading behaviour in an interview transcript. Standard library only.

Usage: python transcript_lint.py transcript.txt --founder NAME [--product WORD ...]
Transcript: one turn per line as "Speaker: text". A line without "Speaker:" continues the previous turn.
Results are prompts for a human reader, not a grade: the rules match English wording only.
"""
import argparse
import json
import re
import sys

YES_NO = re.compile(r"^(?:so |and |but |well |ok |okay )*(?:is|are|was|were|do|does|did|can|could|would|will|should|have|has|had)(?:n't)?\s+(?:you|your|it|this|that|there|they|we|he|she|the)\b", re.I)
HYPOTHETICAL = re.compile(r"\b(?:would you (?:use|buy|pay|like|want)|will you (?:use|buy|pay)|if we (?:built|made|had)|do you like|which features?|what features?|would it be (?:useful|helpful))\b", re.I)
PROBE = re.compile(r"\b(?:tell me more|what do you mean|why (?:does|did|is|was) that|how so|say more|what happened (?:next|then)|can you show me|walk me through)\b", re.I)
PAST = re.compile(r"\b(?:last (?:time|week|month|year|quarter)|yesterday|we (?:tried|paid|bought|hired|spent)|i (?:tried|paid|bought|hired|spent))\b", re.I)


def parse(text):
    turns = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        m = re.match(r"^([^:]{1,40}):\s+(.*)$", line)
        if m:
            turns.append([m[1].strip(), m[2]])
        elif turns:
            turns[-1][1] += " " + line
        else:
            raise ValueError("first line must look like 'Speaker: text'")
    if not turns:
        raise ValueError("transcript is empty")
    return turns


def words(t):
    return len(re.findall(r"\b[\w']+\b", t))


def lint(text, founder, product=()):
    turns = parse(text)
    if founder.lower() not in {s.lower() for s, _ in turns}:
        raise ValueError(f"no turn by founder {founder!r}; speakers: {sorted({s for s, _ in turns})}")
    total = sum(words(t) for _, t in turns) or 1
    mine = [(i, t) for i, (s, t) in enumerate(turns, 1) if s.lower() == founder.lower()]
    other = [t for s, t in turns if s.lower() != founder.lower()]
    yes_no, hypo, double, probes = [], [], [], 0
    for i, t in mine:
        qs = re.findall(r"[^.?!]*\?", t)
        if len(qs) > 1:
            double.append(i)
        yes_no += [i for q in qs if YES_NO.match(q.strip()) and not PROBE.search(q)]
        if HYPOTHETICAL.search(t):
            hypo.append(i)
        probes += len(PROBE.findall(t))
    first, seen = None, 0
    pats = [re.compile(rf"\b{re.escape(p)}\b", re.I) for p in product]
    for s, t in turns:
        if s.lower() == founder.lower() and any(p.search(t) for p in pats):
            first = round(100 * seen / total)
            break
        seen += words(t)
    return {"turns": len(turns), "founder_word_share_pct": round(100 * sum(words(t) for _, t in mine) / total),
            "yes_no_question_turns": yes_no, "hypothetical_or_feature_turns": hypo, "double_question_turns": double,
            "follow_up_probes": probes, "past_event_mentions_by_interviewee": sum(len(PAST.findall(t)) for t in other),
            "product_first_named_at_pct_of_words": first}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("file")
    a.add_argument("--founder", required=True)
    a.add_argument("--product", nargs="*", default=[])
    n = a.parse_args()
    try:
        with open(n.file, encoding="utf-8") as f:
            print(json.dumps(lint(f.read(), n.founder, n.product), indent=2))
    except (OSError, ValueError) as e:
        sys.exit(f"error: {e}")
