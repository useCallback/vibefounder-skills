# Decision debt: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- As-of date. Per decision: name, date raised, people blocked, owners, due date, date decided (blank if open). Dates YYYY-MM-DD.
- People blocked missing: mark unknown; never put 0. A number must be 0 or more.
- No decisions, or an unreadable date: stop and ask. Raised after as-of, or decided outside raised to as-of: error.
- Over about 30 decisions, use the spreadsheet below.

## Steps

1. Split decided from open.
2. Decided: lag = decided - raised, in calendar days. Median lag: sort; middle value, or the mean of the two middle values. None decided: report none.
3. Open: age = as-of - raised, in calendar days (weekends count).
4. Blocked person-days = age x people blocked. Unknown people: show unknown; use 0 for sorting and totals only.
5. Sort by blocked person-days, largest first; ties by age, oldest first.
6. Total = sum of known person-days. Oldest open = largest age (tie: higher in the sorted list).

## Flags, per open decision

- Owners: none = `no owner`; two or more = `N owners`. Exactly one is right.
- `no date` if no due date; `overdue` if due is before as-of (due today is not overdue).
- `people blocked unknown`.
Do not flag decided items. Do not round; all values are whole days unless people blocked is a fraction or a median falls between two values.

## Counting days by hand

Days left in the start month (last day - start day) + full months between + day number in the end month.
Oct 1 to Nov 30: (31 - 1) + 30 = 60.

## Spreadsheet

A name, B raised, C people, D owner count, E due, F decided; as-of date in `$J$1`.
- Age `=IF(F2="",$J$1-B2,"")`; person-days `=IF(F2<>"","",IF(C2="","unknown",($J$1-B2)*C2))`.
- Lag `=IF(F2="","",F2-B2)`, then `=MEDIAN(...)` on that column. Total `=SUM(...)` ignores the word unknown.

## Worked example

As-of 2026-11-30.
- A: raised 10-01, 4 blocked, owner x, due 11-29. Age 60; 60 x 4 = 240. Flag: overdue.
- B: raised 11-01, 10 blocked, owners x and y, no due. Age 29; 29 x 10 = 290. Flags: 2 owners, no date.
- C: raised 11-01, decided 11-08. Lag 7.
- Order: B (290), A (240). Total 530. Oldest open: A. Median lag 7.

## Self-check

Raised + age = as-of for each. Open + decided = all decisions. Recompute the total in a different order. State how many decisions had people unknown, since the total leaves them out.
