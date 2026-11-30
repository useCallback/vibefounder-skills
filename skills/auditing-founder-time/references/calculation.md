# Calendar audit: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- Priorities, ranked, no duplicates (required). Events (required): start, end, category, kind (`meeting` by default, or `solo`).
- Optional: target percent per category; work day (default 09:00 to 18:00, must start before it ends).
- One local time zone, no offsets. Missing category: label `uncategorised`. Unreadable time, or end not after start: stop and ask.
- Limit: over about 30 events, use the spreadsheet below.

## Steps

1. Sort events by start, then end. Hours per event = (end - start) in minutes / 60. Keep full precision.
2. Hours per category = sum. Total = sum of all categories. Overlapping hours are counted twice.
3. Share % = 100 x category hours / total, 1 decimal. Hours shown to 2 decimals.
4. Rank categories by hours, largest first (ties: first seen first). Put the priority rank beside each.
5. Priority hours % = 100 x hours in listed priorities / total, 1 decimal.
6. Overlaps: going down the sorted list, count every event that starts before the latest end so far. Touching is not an overlap.
7. Maker block, for each day touched by any event (meeting or solo; days with no event are skipped):
   - cur = work-day start; best = 0. Take only meetings that overlap the work day, in order.
   - best = larger of best and (meeting start - cur). Then cur = later of cur and meeting end.
   - At the end, best = larger of best and (work-day end - cur). Never below 0. 2 decimals.
   - Solo events never break a block. An event past midnight touches both days.

## Alerts

- Priority 1 is not the largest block: some other category has strictly more hours.
- A listed priority has no hours.
- A target is missed: rounded share is below target (absent category = 0).
- Number of overlapping events, if any; fix before quoting totals.
- Any uncategorised event.

## Spreadsheet

Columns A start, B end, C category, D kind; sort by A then B; data in rows 2 to 400.
- E hours: `=(B2-A2)*24`. Category total: `=SUMIFS(E$2:E$400,C$2:C$400,H2)`. Share: `=ROUND(100*I2/SUM(E$2:E$400),1)`.
- F overlap, from row 3: `=IF(AND(A3<>"",A3<MAX(B$2:B2)),1,0)`; sum column F.
- Maker block for one day: filter to meetings, then use G (cur before this meeting) `=MAX(daystart,MAX of earlier ends)` and gap `=(A2-G2)*24`; add the last gap to the day end.

## Worked example

Priority: recruiting, target 30%. One day: recruiting meeting 10:00-11:00, product meeting 13:00-16:00.
- Hours 1 and 3; total 4. Shares 1/4 = 25.0%, 3/4 = 75.0%. Priority hours 25.0%.
- Gaps: 09-10 = 1, 11-13 = 2, 16-18 = 2. Longest block 2.0 h.
- Two alerts: recruiting is not the largest block (1 of 4 h); recruiting 25% against 30%.
Example 2: meetings 09:00-12:00, 09:30-10:00, 11:00-11:30. Latest end stays 12:00, so 2 overlaps; hours 3 + 0.5 + 0.5 = 4; block 12-18 = 6.0 h.

## Self-check

Shares add to 100% (within rounding). Category hours add to total. Every block is between 0 and the work-day length. Recompute total as sum of ends minus sum of starts.
