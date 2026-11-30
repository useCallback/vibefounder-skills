# Calculation: thesis ledger check

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

- As-of date. Stale limit in whole days (default 45, house rule).
- Bullets, at least one: id, text, key yes or no (default no), and a history of updates: date, confidence 0-100, evidence text.

Stop and ask if there are no bullets, a confidence is missing or outside 0-100, a date is not real, or the latest update is after the as-of date. An empty history is allowed.

## Steps, per bullet

1. Sort the history by date. Confidence now = the last value. No history: no confidence, no age.
2. Age = days from the last update to the as-of date. Count: days left in the first month + full months between + day number in the last month. Month lengths: 31, 28 (29 in leap years), 31, 30, 31, 30, 31, 31, 30, 31, 30, 31. In the same month: subtract the day numbers.
3. Falling = at least four updates, and each of the last three is strictly lower than the one before it. Equal values break the fall.
4. State, first match wins:
   - no history: UNTESTED
   - falling: FALLING
   - age above the stale limit: STALE (exactly 45 days is not stale)
   - otherwise: OK
5. Updates without evidence = number of updates with blank evidence.

Then:

6. Key alerts: every key bullet that is not OK, with its state; for STALE add "treat as falling".
7. Open a pivot review only if at least one key bullet is FALLING. A STALE key bullet raises an alert but does not open the review.

Over about 30 bullets use a spreadsheet; age, with the last date in A2 and the as-of date in B2: `=B2-A2`.

## Worked example (as of 2026-12-01, limit 45)

B1, key: 2026-11-01 70; 11-08 60; 11-15 50 (blank evidence); 11-22 40.
B2, key: 2026-10-01 60. B3, not key: no history. B4, key: 2026-10-17 60.

- B1: 70 > 60 > 50 > 40, four updates, three falls. Age: 8 days left in November + 1 = 9.
- B2: one update, cannot be falling. Age: 30 left in October + 30 in November + 1 = 61; 61 > 45.
- B3: no history.
- B4: 14 + 30 + 1 = 45; 45 is not above 45.

| Bullet | Key | Confidence | Days | State | Without evidence |
|---|---|---|---|---|---|
| B1 | yes | 40 | 9 | FALLING | 1 |
| B2 | yes | 60 | 61 | STALE | 0 |
| B3 | no | none | none | UNTESTED | 0 |
| B4 | yes | 60 | 45 | OK | 0 |

Key alerts: **B1: FALLING; B2: STALE - treat as falling**. Open pivot review: **yes**, because of B1.
If B3 were key, it would add the alert "B3: UNTESTED".

## Self-check

- Add the age back to the last update date: it must land on the as-of date.
- Every bullet has exactly one state; state counts add to the number of bullets.
- Re-read the falls from last to first: each earlier value must be higher.
- Alerts list only key bullets.
