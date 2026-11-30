"""Compare calendar hours with ranked priorities and find maker blocks.

Usage: python calendar_audit.py input.json
{
 "priorities": ["recruiting", "product"],          # ranked, written before opening the calendar
 "targets": {"recruiting": 25},                     # optional, percent of logged hours
 "work_day": ["09:00", "18:00"],                    # optional, used for maker blocks
 "events": [{"start": "2026-11-02T09:00", "end": "2026-11-02T10:00",
             "category": "recruiting", "kind": "meeting"}]  # kind: meeting (default) or solo
}
(Remove the # notes; JSON has no comments.) Use one time zone and leave offsets out.
Overlaps are counted twice and reported. Maker block = longest stretch inside work_day
with no meeting, on days that have any event.
"""
import json
import sys
from datetime import datetime, time, timedelta


def _dt(v, where):
    try:
        d = datetime.fromisoformat(v)
    except (TypeError, ValueError):
        raise ValueError(f"{where}: use YYYY-MM-DDTHH:MM, got {v!r}")
    if d.tzinfo:
        raise ValueError(f"{where}: convert to one local time zone and drop the offset")
    return d


def audit(data):
    events, pri = data.get("events") or [], data.get("priorities") or []
    if not events or not pri:
        raise ValueError("need non-empty 'priorities' and 'events'")
    if len(set(pri)) != len(pri):
        raise ValueError("'priorities' has duplicates")
    ws, we = (time.fromisoformat(t) for t in data.get("work_day", ["09:00", "18:00"]))
    if ws >= we:
        raise ValueError("work_day must start before it ends")
    hours, rows = {}, []
    for i, e in enumerate(events):
        s, f = _dt(e.get("start"), f"event {i} start"), _dt(e.get("end"), f"event {i} end")
        if f <= s:
            raise ValueError(f"event {i}: end must be after start")
        kind = e.get("kind", "meeting")
        if kind not in ("meeting", "solo"):
            raise ValueError(f"event {i}: kind must be meeting or solo")
        c = e.get("category") or "uncategorised"
        hours[c] = hours.get(c, 0) + (f - s).total_seconds() / 3600
        rows.append((s, f, kind))
    total = sum(hours.values())
    rows.sort()
    overlaps, latest = 0, None
    for s, f, _ in rows:
        if latest and s < latest:
            overlaps += 1
        latest = max(latest, f) if latest else f
    share = {c: round(100 * h / total, 1) for c, h in hours.items()}
    ordered = sorted(hours, key=lambda c: -hours[c])
    listed = [{"category": c, "hours": round(hours[c], 2), "share_pct": share[c],
               "hour_rank": ordered.index(c) + 1,
               "priority_rank": pri.index(c) + 1 if c in pri else None} for c in ordered]
    alerts = []
    top = hours.get(pri[0], 0)
    if any(h > top for c, h in hours.items() if c != pri[0]):
        alerts.append(f"priority 1 '{pri[0]}' is not the largest block ({round(top, 2)} h of {round(total, 2)})")
    alerts += [f"priority '{p}' has no hours" for p in pri if p not in hours]
    for c, t in (data.get("targets") or {}).items():
        if share.get(c, 0) < t:
            alerts.append(f"'{c}' is {share.get(c, 0)}%, target {t}%")
    if overlaps:
        alerts.append(f"{overlaps} overlapping event(s) counted twice; fix before quoting totals")
    if "uncategorised" in hours:
        alerts.append("some events have no category")
    blocks, day = {}, rows[0][0].date()
    last = max(f for _, f, _ in rows)
    while datetime.combine(day, time()) < last:
        mid = datetime.combine(day, time())
        nxt, lo, hi = mid + timedelta(days=1), datetime.combine(day, ws), datetime.combine(day, we)
        if any(s < nxt and f > mid for s, f, _ in rows):
            cur, best = lo, 0.0
            for s, f, kind in rows:
                if kind == "meeting" and s < hi and f > lo:
                    best = max(best, (s - cur).total_seconds() / 3600)
                    cur = max(cur, f)
            best = max(best, (hi - cur).total_seconds() / 3600, 0)
            blocks[day.isoformat()] = round(best, 2)
        day += timedelta(days=1)
    return {"total_hours": round(total, 2), "categories": listed,
            "priority_hours_pct": round(100 * sum(hours.get(p, 0) for p in pri) / total, 1),
            "longest_maker_block_by_day": blocks, "alerts": alerts}


if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf8") as fh:
            print(json.dumps(audit(json.load(fh)), indent=2))
    except (IndexError, OSError, ValueError) as e:
        sys.exit(f"error: {e}\n{__doc__}")
