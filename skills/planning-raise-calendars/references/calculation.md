# Raise calendar by hand

## Inputs
- `as_of` date; `cash` (zero or more).
- `net_burn_last_months`: 3 to 6 actual monthly falls in the bank balance (4 when available). Negative = cash went up.
- `checks_needed` (above zero); `conversion` (above 0, up to 1): first conversations that become checks. Techstars managers report 1% to 4%; use the founder's own when known.
- `minutes_per_conversation` (default 30) and `meetings_per_week` (default 10), above zero.
Missing number: ask.

## Steps
1. Average burn = sum ÷ number of months.
2. Conversations = checks_needed ÷ conversion, rounded up. Meeting hours = conversations × minutes ÷ 60, 1 decimal. Weeks = conversations ÷ meetings per week, rounded up. (A whole-number result stays as it is.)
3. Average burn 0 or less: no zero-cash date; "cash did not fall on average". Stop here.
4. Runway months = cash ÷ average burn (show 1 decimal, keep full precision).
5. Zero-cash date = as_of + whole part of (months × 365.25 ÷ 12) days.
6. Conservative zero-cash date: the same with the **largest** monthly burn.
7. From the base zero-cash date go back 12 months (begin broad planning), 9 (serious preparation), 6 (latest normal raise start). Same day number; if that month is shorter, use its last day (31 August 2028 back 6 = 29 February 2028).
8. Each date: passed = before as_of. Season is read for the later of that date and as_of. Also read the season today.
9. Red flag = runway months ≤ 6.

## US season table (approximate; first match wins)
| Date | Season |
|---|---|
| Thanksgiving (4th Thursday of November) to year end, or before 5 January | nearly dead (holidays) |
| 5 January to 10 March | hot |
| 11 March to 9 April | not rated (spring break) |
| 10 April to 10 June | slower |
| 11 June to Labor Day (1st Monday of September, included) | thin, less competition |
| After Labor Day to the day before Thanksgiving | hot |

2026: Labor Day 7 September, Thanksgiving 26 November. For other years read a calendar.

## Spreadsheet
`=AVERAGE(burns)`; zero date `=asof+INT(cash/avg*365.25/12)`; back `=EDATE(zero,-9)`; `=ROUNDUP(checks/conversion,0)`; Labor Day for a year in A1 `=DATE(A1,9,1)+MOD(9-WEEKDAY(DATE(A1,9,1)),7)`; Thanksgiving `=DATE(A1,11,1)+MOD(12-WEEKDAY(DATE(A1,11,1)),7)+21`.

## Worked example
As of 2026-12-01, cash 900,000, burns 70,000, 80,000, 75,000, 75,000, 8 checks, 4% conversion, 30 minutes, 10 a week.
- Average 300,000 ÷ 4 = 75,000. Conversations 8 ÷ 0.04 = 200. Hours 200 × 30 ÷ 60 = 100. Weeks 20.
- Runway 900,000 ÷ 75,000 = 12.0. Days 12 × 30.4375 = 365.25 → 365. Zero cash 2027-12-01.
- Conservative: 900,000 ÷ 80,000 = 11.25; × 30.4375 = 342.42 → 342 days: 2027-11-08.
- Planning 2026-12-01 (not passed; nearly dead). Preparation 2027-03-01 (hot). Latest start 2027-06-01 (slower). Today: nearly dead. Red flag no.
- With cash 300,000 the runway is 4 months: red flag yes.

## Self-check
- Months × average burn = cash. The conservative date is never after the base date.
- Conversations × conversion ≥ checks; with one conversation fewer it is below.
- Count the days between the two dates again with a calendar or spreadsheet.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
