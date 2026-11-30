# Market cash model by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Inputs (one currency)
- launch cost: paid at the start of the launch month, 0 or more.
- monthly contribution: cash by market age, month 1, 2, ...; negative = loss. The last value repeats. Not empty.
- markets: 1 or more. gap: months between launches, 0 or more (0 = all in month 1). horizon: months, 1 or more.
- overruns: 0, 0.5 and 1.0 unless given.
- (markets - 1) x gap must be smaller than horizon, or the last launch is missed: stop and lengthen the horizon.
Contribution by age unknown: ask for data from a mature market. Do not guess.

## Adjust for an overrun o
- launch cost x (1 + o). Negative contributions x (1 + o). Zero and positive ones do not change.

## One market
Cash = -launch cost. Add month 1, 2, ... The payback month is the first with cash at 0 or more; "none within horizon" otherwise.

## All markets
Market number k (0, 1, 2 ...) has age = t - k x gap in month t. Only ages 1 and up count.
Start: cash 0, lowest 0 in month 0. For each month t = 1 to horizon, in this order:
1. Subtract the launch cost for every market with age 1. If cash is below the lowest so far, record it and month t.
2. Add the contribution of every market with age 1 or more. If cash is below the lowest so far, record it and month t.
Step 1 comes first because the money leaves before the month earns. Report lowest, its month, and final cash. A tie keeps the earlier month.
Show whole units. Do not round inside.

## Spreadsheet
Sheet Con, row 1 header: A age, B contribution, one row per age up to the horizon, last value repeated, already adjusted for the overrun.
Month t in A2 down; one column per market, k typed in row 1 (B1 = 0, C1 = 1 ...): `=IF($A2-B$1*gap>=1,INDEX(Con!$B:$B,$A2-B$1*gap+1),0)`, with gap as a cell.
- Launches: launch cost x number of markets with age 1 in this month.
- Before earning: previous cash - launches. After: that + sum of market columns. Lowest = MIN of both columns and 0.

## Worked example
Launch 100; contribution -20, 10, 60 (repeats); 2 markets, 1 month apart; horizon 6; overrun 0%.
One market: -100, then -120, -110, -50, +10. Payback month 4.

| Month | After launch | Contributions | End cash |
|---|---|---|---|
| 1 | -100 | -20 | -120 |
| 2 | -220 | +10 - 20 = -10 | -230 |
| 3 | -230 | +60 + 10 = 70 | -160 |
| 4 | -160 | +120 | -40 |
| 5 | -40 | +120 | 80 |
| 6 | 80 | +120 | 200 |

Lowest -230 in month 2; after 6 months 200.
Overrun 50%: launch 150, first month -30. Payback month 5; lowest -350 in month 2; final 80.
Overrun 100%: launch 200, first month -40. One market -200, then -240, -230, -170, -110, -50, +10: month 6.
All: -240 in month 1; -440 + 10 - 40 = -470 (lowest, month 2); then -400, -280, -160, -40.

## Self-check
- Final cash = sum of each market's own total at its own age. Market 1, six months: -100 - 20 + 10 + 4 x 60 = 130. Market 2, five months: 70. Together 200.
- Lowest cash never rises when the overrun grows.
- Compare the lowest cash with cash in the bank less the core's own burn.
