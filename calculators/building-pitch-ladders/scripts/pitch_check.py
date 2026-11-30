#!/usr/bin/env python3
"""Word count, speaking time and wording flags for a spoken pitch. Standard library only.

Usage: python pitch_check.py pitch.txt --seconds 120 [--wpm 130]
Flags are prompts to look, not verdicts. English only. The word list is a house list.
"""
import argparse
import json
import re
import sys

JARGON = ["platform", "leverage", "synergy", "revolutionary", "revolutionize", "disrupt", "disruptive", "ecosystem", "paradigm",
          "next-generation", "cutting-edge", "seamless", "end-to-end", "holistic", "game-changing", "world-class", "ai-powered",
          "best-in-class", "turnkey", "empower", "unlock", "solution"]
HEDGES = ["kind of", "sort of", "basically", "i think", "we think", "we hope", "maybe", "hopefully", "a bit", "um", "uh", "you know"]


def find(words, low):
    return [w for w in words if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low)]


def analyze(text, seconds, wpm=130):
    if seconds <= 0 or not 60 <= wpm <= 220:
        raise ValueError("seconds must be positive and wpm between 60 and 220")
    words = re.findall(r"[^\s]*\w[^\s]*", text)
    if not words:
        raise ValueError("the pitch is empty")
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if re.search(r"\w", s)]
    lengths = [len(re.findall(r"[^\s]*\w[^\s]*", s)) for s in sentences]
    low = text.lower()
    estimate = len(words) / wpm * 60
    return {"words": len(words), "estimated_seconds": round(estimate), "limit_seconds": seconds, "fits": estimate <= seconds,
            "words_to_cut": max(0, len(words) - int(seconds * wpm / 60)), "first_sentence_words": lengths[0],
            "first_sentence": sentences[0], "longest_sentence_words": max(lengths),
            "number_count": len(re.findall(r"(?<![\w.,])\d[\d,.]*", text)),
            "jargon": find(JARGON, low), "hedges": find(HEDGES, low)}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("file")
    a.add_argument("--seconds", type=float, required=True)
    a.add_argument("--wpm", type=float, default=130)
    a = a.parse_args()
    try:
        with open(a.file, encoding="utf-8") as f:
            print(json.dumps(analyze(f.read(), a.seconds, a.wpm), indent=2))
    except (ValueError, OSError) as e:
        sys.exit(f"Input error: {e}")
