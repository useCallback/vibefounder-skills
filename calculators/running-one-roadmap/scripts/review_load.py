"""Weekly founder review time, owner load and dependency map for a project inventory.

Usage: python review_load.py input.json
{"projects": [{"name": "Search", "owner": "Ana", "cadence_weeks": 2, "minutes": 60,
               "depends_on": ["Data"], "status": "green"}]}
cadence_weeks: 1, 2, 4, 8 or 12. status (shipping date only): green, yellow or red.
"""
import json
import sys


def load_report(data):
    ps = data.get("projects") or []
    if not ps:
        raise ValueError("'projects' is empty")
    names = [p.get("name") for p in ps]
    if None in names or len(set(names)) != len(names):
        raise ValueError("every project needs a unique name")
    weekly, owners, deps, status, warn = 0.0, {}, {}, {}, []
    for p in ps:
        n = p["name"]
        if p.get("cadence_weeks") not in (1, 2, 4, 8, 12):
            raise ValueError(f"{n}: cadence_weeks must be 1, 2, 4, 8 or 12")
        if not isinstance(p.get("minutes"), (int, float)) or p["minutes"] <= 0:
            raise ValueError(f"{n}: minutes must be > 0")
        if p.get("status") not in ("green", "yellow", "red"):
            raise ValueError(f"{n}: status must be green, yellow or red")
        weekly += p["minutes"] / p["cadence_weeks"]
        status[p["status"]] = status.get(p["status"], 0) + 1
        if not p.get("owner"):
            warn.append(f"{n}: no owner (has its advocate left?)")
        else:
            owners[p["owner"]] = owners.get(p["owner"], 0) + 1
        for d in sorted(set(p.get("depends_on") or [])):
            deps.setdefault(d, []).append(n)
            if d not in names:
                warn.append(f"{n} depends on '{d}', which is not in the inventory")
    graph = {p["name"]: [d for d in p.get("depends_on") or [] if d in names] for p in ps}

    def in_loop(start):
        todo, seen = list(graph[start]), set()
        while todo:
            x = todo.pop()
            if x == start:
                return True
            if x not in seen:
                seen.add(x)
                todo += graph[x]
        return False
    loops = sorted(n for n in names if in_loop(n))
    if loops:
        warn.append("circular dependency: " + ", ".join(loops))
    return {"projects": len(ps), "review_hours_per_week": round(weekly / 60, 2), "projects_per_owner": owners,
            "most_depended_on": sorted(((k, len(v)) for k, v in deps.items()), key=lambda x: (-x[1], x[0])),
            "status": status, "warnings": warn}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as fh:
            print(json.dumps(load_report(json.load(fh)), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
