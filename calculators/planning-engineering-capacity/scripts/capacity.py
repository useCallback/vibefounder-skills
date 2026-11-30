"""Monthly squad dashboard: output per ramped engineer, time split, date hits, hire absorption.

Usage: python capacity.py input.json
{"squads": [{"name": "Core", "engineers": 8, "ramped": 6, "announcements": 9,
             "time_pct": {"keep_running": 30, "debt": 20, "new_value": 50},
             "dates_due": 10, "dates_hit": 9, "absorb": 2, "planned_hires": 3}]}
Date bands: 90+ expected, 85+ fine, 80 or less worrying (Epling, Vanta); the gap between is "watch" (house rule).
"""
import json
import sys


def dashboard(data):
    if not data.get("squads"):
        raise ValueError("'squads' is empty")
    out = []
    for s in data["squads"]:
        n, flags = s.get("name") or "unnamed", []
        for k in ("engineers", "ramped", "announcements", "dates_due", "dates_hit", "absorb", "planned_hires"):
            if isinstance(s.get(k), bool) or not isinstance(s.get(k), (int, float)) or s[k] < 0:
                raise ValueError(f"{n}: {k} must be a number >= 0")
        t = s.get("time_pct") or {}
        if set(t) != {"keep_running", "debt", "new_value"} or abs(sum(t.values()) - 100) > 1:
            raise ValueError(f"{n}: time_pct needs keep_running, debt, new_value adding to 100")
        if s["ramped"] > s["engineers"] or s["dates_hit"] > s["dates_due"]:
            raise ValueError(f"{n}: ramped <= engineers and dates_hit <= dates_due required")
        per = round(s["announcements"] / s["ramped"], 2) if s["ramped"] else None
        rate = round(100 * s["dates_hit"] / s["dates_due"], 1) if s["dates_due"] else None
        band = ("no data" if rate is None else "expected" if rate >= 90 else "fine" if rate >= 85
                else "watch" if rate > 80 else "worrying")
        if s["dates_due"] < 10:
            flags.append("fewer than 10 dates: weak evidence")
        if t["debt"] < 20:
            flags.append("engineering-led capacity below 20%")
        if s["planned_hires"] > s["absorb"]:
            flags.append(f"{s['planned_hires'] - s['absorb']} hire(s) more than it can absorb")
        out.append({"squad": n, "announcements_per_ramped_engineer": per, "date_hit_pct": rate, "date_band": band,
                    "time_pct": t, "flags": flags})
    return out


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as fh:
            print(json.dumps(dashboard(json.load(fh)), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
