#!/usr/bin/env python3
"""Check interview scorecards for coverage, evidence and disagreement. It never ranks or decides.
Standard library only.

Usage: python scorecards.py input.json
{"competencies": {"debugging": {"must_have": true}, "writing": {"must_have": false}},
 "scores": [{"candidate": "C1", "interviewer": "I1", "competency": "debugging", "score": 3,
             "evidence": "Found the race in 12 minutes by bisecting"}],
 "stages": [{"name": "onsite", "entered": 10, "passed": 4, "days": [3, 5, 9]}]}
Scores 1 to 4: 1 no, 2 below the bar, 3 meets, 4 strong (no neutral). Use candidate codes, not names.
stages is optional; days lists days each finished candidate spent in the stage.
"""
import json
import re
import statistics
import sys

BANNED = re.compile(r"\b(age|gender|sex|race|ethnicity|religion|nationality|accent|marital|family|pregnan\w*|"
                    r"disability|cultur(e|al) fit|likeab\w*|personality|attractive\w*)\b", re.I)


def run(d):
    comps = d["competencies"]
    if not comps:
        raise ValueError("competencies must not be empty")
    for c in comps:
        if BANNED.search(c):
            raise ValueError(f"'{c}' is not a job-related competency; name the observable behavior instead")
    seen, by, inter = set(), {}, {}
    for s in d["scores"]:
        if s["competency"] not in comps:
            raise ValueError(f"unknown competency {s['competency']}")
        if type(s["score"]) is not int or s["score"] not in (1, 2, 3, 4):
            raise ValueError("scores must be 1, 2, 3 or 4")
        key = (s["candidate"], s["interviewer"], s["competency"])
        if key in seen:
            raise ValueError(f"duplicate score {key}")
        seen.add(key)
        by.setdefault(s["candidate"], {}).setdefault(s["competency"], []).append(s)
        inter.setdefault(s["interviewer"], []).append(s["score"])
    out = {}
    for cand, m in by.items():
        out[cand] = {
            "scores": {c: {s["interviewer"]: s["score"] for s in m[c]} for c in m},
            "not_covered": [c for c in comps if c not in m],
            "must_have_below_bar": [c for c, v in comps.items()
                                    if v.get("must_have") and any(s["score"] < 3 for s in m.get(c, []))],
            "interviewers_disagree": [c for c, v in m.items()
                                      if max(x["score"] for x in v) - min(x["score"] for x in v) >= 2],
            "no_usable_evidence": [f"{s['interviewer']}/{s['competency']}" for v in m.values() for s in v
                                   if len(str(s.get("evidence") or "").split()) < 5]}
    stages = []
    for st in d.get("stages", []):
        if st["entered"] < 1 or not 0 <= st["passed"] <= st["entered"]:
            raise ValueError("a stage needs entered >= 1 and passed between 0 and entered")
        stages.append({"name": st["name"], "pass_pct": round(100 * st["passed"] / st["entered"], 1),
                       "median_days": statistics.median(st["days"]) if st.get("days") else None})
    n = len(d["scores"])
    weak = sum(len(v["no_usable_evidence"]) for v in out.values())
    return {"candidates": out, "scores_with_evidence_pct": round(100 * (n - weak) / n, 1) if n else None,
            "interviewer_spread": {k: {"count": len(v), "mean": round(statistics.mean(v), 2),
                                       "stdev": round(statistics.pstdev(v), 2)} for k, v in inter.items()},
            "stages": stages, "note": "Evidence check only. People decide. Scores are not averaged across competencies."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(run(json.load(f)), indent=2))
    except (KeyError, ValueError, TypeError, OSError, AttributeError) as e:
        sys.exit(f"Input error: {e!r}")
