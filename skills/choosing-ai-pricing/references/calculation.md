# Margin stress test by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Up to about 30 customers: a table. More: the spreadsheet.

## Inputs
- plan: base fee per month; included units (0 if absent); overage price per unit (0 if absent); cap = units served per customer per month (blank = no cap; use above it is not served).
- cost per unit in cash, not free credits; fixed cost per customer per month (0 if absent).
- usage: real monthly units per customer (best), not empty, none negative.
- cost multipliers: 1, 1.5 and 2 unless given.
Base, cost or usage missing: ask. Do not guess.

## Steps, for each multiplier
1. unit cost = cost per unit x multiplier. The fixed cost is not multiplied.
2. For each customer:
   - served = smaller of units and cap (units when there is no cap)
   - revenue = base + larger of 0 and (served - included) x overage
   - margin = revenue - served x unit cost - fixed cost
3. Total revenue and total margin. Gross margin = total margin / total revenue ("n/a" when revenue is 0).
4. Losing customers = number with margin strictly below 0.
5. Worst customer = smallest margin.
Show gross margin as whole percent, worst to 2 decimals.

## Spreadsheet
B1 base, B2 included, B3 overage, B4 cap (a huge number for none), B5 unit cost x multiplier, B6 fixed. Units in A10:A500.
- B10 served `=MIN(A10,$B$4)`; C10 `=$B$1+MAX(0,B10-$B$2)*$B$3`; D10 `=C10-B10*$B$5-$B$6`. Fill down to the last customer only.
- margin `=SUM(D10:D500)/SUM(C10:C500)`; losing `=COUNTIF(D10:D500,"<0")`; worst `=MIN(D10:D500)`.

## No usage list: a labelled guess
Needs a median and a 95th percentile, 0 < median < p95. The assumed shape is lognormal (a few very heavy users):
- sigma = ln(p95 / median) / 1.644854
- 20 sample customers, i = 1 to 20: `=median*EXP(sigma*NORM.S.INV((i-0.5)/20))`
Run the steps on these 20 and write "guessed spread, 20 fixed points". This replaces a random draw of thousands of
customers: totals are close, not identical, and the worst point is milder than a real worst customer.
So add one separate stress customer (house rule: 3 x p95) and show its margin. One point stands for 5% of customers.
Median 500, p95 8,000: sigma = ln(16) / 1.644854 = 1.685614. First points 18.4, 44.2, 71.9; last 3,476.1, 5,659.6, 13,607.2.

## Worked example
Base 50, included 1,000, overage 0.05, no cap, unit cost 0.02, fixed 2. Units 200, 900, 1,500, 12,000.
| Units | Revenue | Margin x1 | x1.5 (0.03) | x2 (0.04) |
|---|---|---|---|---|
| 200 | 50 | 50 - 4 - 2 = 44 | 42 | 40 |
| 900 | 50 | 50 - 18 - 2 = 30 | 21 | 12 |
| 1,500 | 50 + 500 x 0.05 = 75 | 75 - 30 - 2 = 43 | 28 | 13 |
| 12,000 | 50 + 11,000 x 0.05 = 600 | 600 - 240 - 2 = 358 | 238 | 118 |
| Total | 775 | 475 | 329 | 183 |

Gross margin 61%, 42%, 24%. Nobody loses money. Worst 30, 21, 12.
Second case: base 10, no overage, unit cost 1, units 5 and 20: margins 5 and -10, gross margin -5 / 20 = -25%, 1 of 2 loses, worst -10.
Cap case: base 50, included 100, overage 0.1, cap 200, unit cost 0.2, fixed 5, use 1,000: served 200, revenue 60, margin 60 - 40 - 5 = 15.

## Self-check
- Total margin = total revenue - total served x unit cost - customers x fixed. Above: 775 - 14,600 x 0.02 - 8 = 475.
- From x1 to x2 the margin falls by served x cost per unit: 14,600 x 0.02 = 292 = 475 - 183.
- If overage is below the unit cost, every extra unit loses money: say so.
