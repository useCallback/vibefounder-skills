"""Check an OKR draft for gaps, shared-resource overload, and alignment answers.

Usage: python plan_check.py input.json
{"start": "2027-01-01", "end": "2027-03-31", "overload_at": 3,
 "objectives": [{"name": "Enterprise ready", "key_results": [
    {"text": "SSO live for 3 customers", "owner": "Ana", "due": "2027-02-28", "needs": ["security"]}]}],
 "quiz": {"goals": ["a", "b", "c"], "answers": {"p1": ["a", "b", "c"]}}}
quiz is optional. It compares exact words: first map paraphrases to the same label by hand.
"""
import json
import sys
from datetime import date


def _d(v, where):
    try:
        return date.fromisoformat(v)
    except (TypeError, ValueError):
        raise ValueError(f"{where}: use YYYY-MM-DD, got {v!r}")


def check(data):
    start, end = _d(data.get("start"), "start"), _d(data.get("end"), "end")
    if end <= start:
        raise ValueError("end must be after start")
    if not data.get("objectives"):
        raise ValueError("'objectives' is empty")
    limit, problems, load, owners = data.get("overload_at", 3), [], {}, {}
    for o in data["objectives"]:
        krs = o.get("key_results") or []
        if not krs:
            problems.append(f"{o.get('name')}: no key results")
        for k in krs:
            label, owner = k.get("text") or "(no text)", k.get("owner")
            if not owner or isinstance(owner, list):
                problems.append(f"{label}: needs exactly one owner")
            else:
                owners[owner] = owners.get(owner, 0) + 1
            if not k.get("due"):
                problems.append(f"{label}: no date")
            elif not start <= _d(k["due"], f"{label} due") <= end:
                problems.append(f"{label}: date outside the plan period")
            for n in set(k.get("needs") or []):
                load.setdefault(n, []).append(label)
    out = {"problems": problems, "overloaded": {n: v for n, v in load.items() if len(v) >= limit},
           "key_results_per_owner": owners}
    q = data.get("quiz")
    if q:
        if not isinstance(q.get("goals"), list) or not isinstance(q.get("answers"), dict):
            raise ValueError("quiz needs 'goals' (list) and 'answers' (person -> list)")
        goals = [g.strip().lower() for g in q["goals"]]
        ans = [[g.strip().lower() for g in a] for a in q["answers"].values()]
        out["quiz"] = {"asked": len(ans), "same_goals_same_order": sum(a == goals for a in ans),
                       "same_goals_any_order": sum(sorted(a) == sorted(goals) for a in ans)}
    return out


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as fh:
            print(json.dumps(check(json.load(fh)), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
