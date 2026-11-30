#!/usr/bin/env python3
"""Check a cold email draft against simple rules. Standard library only, no network.

Usage: python lint_email.py draft.txt [--max-words 75] [--max-sentences 8]
Draft format: optional first line "Subject: ...", then the body.
Put the signature, address and opt-out below a line containing only "--";
that footer is not counted in the length.
"""
import argparse
import re
import sys

JARGON = ["synergy", "leverage", "cutting-edge", "best-in-class", "revolutionary", "game-changing", "seamless",
          "world-class", "next-generation", "hope this email finds you", "touch base", "circle back"]
PUSHY = ["act now", "last chance", "expires today", "limited time", "only a few spots"]


def parse(text):
    lines = text.replace("\r\n", "\n").strip().split("\n")
    subject = ""
    if lines and lines[0].lower().startswith("subject:"):
        subject = lines.pop(0).split(":", 1)[1].strip()
    footer = ""
    for i, line in enumerate(lines):
        if line.strip() == "--":
            footer = "\n".join(lines[i + 1:]).strip()
            lines = lines[:i]
            break
    return subject, "\n".join(lines).strip(), footer


def lint(text, max_words=75, max_sentences=8):
    if max_words < 1 or max_sentences < 1:
        raise ValueError("limits must be positive")
    subject, body, footer = parse(text)
    if not body:
        raise ValueError("email body is empty")
    links = re.findall(r"https?://\S+|\bwww\.\S+", body)
    plain = re.sub(r"https?://\S+|\bwww\.\S+", "LINK", body)
    paras = [p.strip() for p in re.split(r"\n\s*\n", plain) if p.strip()]
    # A short greeting such as "Hi Ana," is not a sentence of its own.
    if len(paras) > 1 and paras[0].endswith(",") and len(paras[0].split()) <= 4:
        paras = paras[1:]
    content = "\n\n".join(paras)
    words = len(plain.split())
    sentences = len([s for p in paras for s in re.split(r"(?<=[.!?])\s+", p) if re.search(r"\w", s)])
    questions = content.count("?")
    low = plain.lower()
    issues = []
    if not subject:
        issues.append("no subject line")
    if re.match(r"(re|fwd?):", subject, re.I):
        issues.append("subject starts with Re/Fwd: misleading on a first message")
    if words > max_words:
        issues.append(f"{words} words, limit {max_words}")
    if sentences > max_sentences:
        issues.append(f"{sentences} sentences, limit {max_sentences}")
    if questions > 1:
        issues.append(f"{questions} questions: keep one ask")
    if questions == 0:
        issues.append("no question: check that there is one clear ask")
    if len(links) > 1:
        issues.append(f"{len(links)} links: keep at most one")
    if re.search(r"<[a-zA-Z/][^>]*>", body):
        issues.append("HTML found: use plain text")
    if re.search(r"\{\{?[^}]*\}?\}|\[[A-Za-z _]+\]|<<[^>]*>>", body + subject):
        issues.append("unfilled placeholder")
    if re.match(r"I\b", content):
        issues.append('opens with "I": open with the reader')
    issues += [f"stock phrase: {j}" for j in JARGON if j in low]
    issues += [f"pressure phrase: {p} (only if true, usually cut)" for p in PUSHY if p in low]
    if not re.search(r"unsubscribe|opt out|opt-out|not hear from|stop emailing", (body + footer).lower()):
        issues.append("no way to opt out found")
    if not re.search(r"\d", footer):
        issues.append("no postal address found below '--' (check the law that applies)")
    return {"words": words, "sentences": sentences, "questions": questions, "links": len(links), "issues": issues}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--max-words", type=int, default=75)
    ap.add_argument("--max-sentences", type=int, default=8)
    n = ap.parse_args()
    try:
        with open(n.file, encoding="utf-8-sig") as f:
            r = lint(f.read(), n.max_words, n.max_sentences)
    except (OSError, ValueError) as e:
        sys.exit(f"Input error: {e}")
    print(", ".join(f"{k}={v}" for k, v in r.items() if k != "issues"))
    for x in r["issues"] or ["no rule broken (this does not check truth, research quality or law)"]:
        print("-", x)
