"""Laughs per minute and silent stretches from a timestamped transcript.

Usage: python laughs.py talk.txt [--end 20:00] [--gap 60]
A line starts with [mm:ss], mm:ss or hh:mm:ss (decimals allowed); SRT/VTT arrows also work.
Lines without a time join the previous one. Mark each AUDIBLE laugh as [laugh] or (laughter).
A laugh is timed at the start of its line, so use short lines. Without --end the talk ends at
the last timestamp. Use the same marking rule every time, or scores are not comparable.
"""
import argparse
import json
import re
import sys

STAMP = re.compile(r"^\s*[\[(]?((?:\d{1,2}:)?\d{1,3}:\d{2}(?:[.,]\d+)?)[\])]?\s*(.*)$")
LAUGH = re.compile(r"[\[(]\s*(?:audience\s+)?(?:laughs?|laughter)\s*[\])]", re.I)


def secs(t):
    try:
        parts = [float(x) for x in t.replace(",", ".").split(":")]
    except ValueError:
        raise ValueError(f"bad time {t!r}: use mm:ss or hh:mm:ss")
    if len(parts) not in (2, 3) or parts[-1] >= 60 or (len(parts) == 3 and parts[1] >= 60):
        raise ValueError(f"bad time {t!r}: use mm:ss or hh:mm:ss")
    v = 0.0
    for p in parts:
        v = v * 60 + p
    return v


def clock(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"


def score(text, end=None, gap=60):
    cues, cue_end = [], 0.0
    for line in text.splitlines():
        if not line.strip() or line.strip().startswith("WEBVTT"):
            continue
        m = STAMP.match(line)
        if m:
            rest = m[2]
            if rest.startswith("-->"):
                tail = STAMP.match(rest[3:])
                if tail:
                    cue_end = max(cue_end, secs(tail[1]))
                rest = ""
            cues.append([secs(m[1]), rest])
        elif cues and not line.strip().isdigit():  # bare digits are SRT counters
            cues[-1][1] += " " + line.strip()
    if not cues:
        raise ValueError("no timestamped lines found")
    times = [c[0] for c in cues]
    if times != sorted(times):
        raise ValueError("timestamps go backwards")
    stop = end if end is not None else max(cue_end, times[-1])
    if stop < times[-1] or stop <= 0:
        raise ValueError("end must be after the last timestamp")
    laughs = [t for t, s in cues for _ in LAUGH.findall(s)]
    words = sum(len(re.findall(r"[\w'’-]+", LAUGH.sub(" ", s))) for _, s in cues)
    marks = [0.0] + laughs + [stop]
    gaps = [(b - a, a, b) for a, b in zip(marks, marks[1:])]
    big = max(gaps)
    minutes = int(stop // 60) + (1 if stop % 60 or stop in laughs else 0)
    return {"minutes": round(stop / 60, 2), "laughs": len(laughs),
            "laughs_per_minute": round(len(laughs) / (stop / 60), 2),
            "words_per_laugh": round(words / len(laughs), 1) if laughs else None,
            "longest_gap": {"seconds": round(big[0], 1), "from": clock(big[1]), "to": clock(big[2])},
            "gaps_over_limit": [{"from": clock(a), "to": clock(b), "seconds": round(g, 1)} for g, a, b in gaps if g > gap],
            "laughs_by_minute": [sum(i * 60 <= t < (i + 1) * 60 for t in laughs) for i in range(minutes)]}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("file")
    a.add_argument("--end")
    a.add_argument("--gap", type=float, default=60)
    x = a.parse_args()
    try:
        with open(x.file, encoding="utf-8-sig") as fh:
            print(json.dumps(score(fh.read(), secs(x.end) if x.end else None, x.gap), indent=2))
    except (OSError, ValueError) as e:
        sys.exit(f"error: {e}")
