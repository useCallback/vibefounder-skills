# Calculation: growth slope before and after launch

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

- One row per day: date (YYYY-MM-DD) and value (for example daily signups). Missing days are fine; do not fill them.
- Launch date. Skip: default 2 days, 0 or more (drops launch day and the next skip - 1 days from the "after" side, so the spike is not read as growth).

Stop and ask if a date or value is not valid, a date appears twice, skip is negative, or either side has no row. Over about 14 rows on a side use a spreadsheet.

## Steps

1. Sort by date. Before = dates earlier than launch. After = dates on or later than launch + skip days. Rows between are ignored.
2. For each side, x = calendar days since that side's first date; y = value.
3. Mean x, mean y. Slope = sum of (x - mean x)(y - mean y) / sum of (x - mean x)^2. Unit: change in value per day.
4. A side with one row has no slope; then there is no change.
5. Change = slope after - slope before.
6. Thin = the smaller side has fewer than 14 rows: warn that weekly rhythm may mislead.
7. Report rows on each side, both slopes, change, thin. Always add: a change after launch is not proof that the launch caused it.

No rounding is fixed; show 2 to 4 decimals and keep full precision inside.

## Spreadsheet

Dates in A, values in B, sorted. If before is rows 2-32 and after is rows 35-65:
- Before `=SLOPE(B2:B32,A2:A32)`; after `=SLOPE(B35:B65,A35:A65)`; change = after - before.
- Rows `=COUNT(B2:B32)`. Duplicate date `=IF(COUNTIF(A:A,A2)>1,"DUPLICATE","")`.

## Worked example 1 (launch 2026-03-04, skip 2)

Values from 2026-03-01: 1, 2, 3, 500, 400, 10, 13, 16.

- Before: 1, 2, 3 (March 1-3). After starts March 6: 10, 13, 16. March 4-5 (500, 400) are ignored.
- Before: x 0, 1, 2; mean x 1; mean y 2. Products (-1)(-1) + 0 + (1)(1) = 2; squares 1 + 0 + 1 = 2. Slope **1**.
- After: x 0, 1, 2; mean y 13. Products (-1)(-3) + 0 + (1)(3) = 6; squares 2. Slope **3**.
- Change **+2** per day. 3 rows on each side: thin, warn.

## Worked example 2 (one side, with a missing day)

Jan 1: 4; Jan 2: 7; Jan 4: 8; Jan 5: 11. x = 0, 1, 3, 4; mean x 2; mean y 7.5.

| x - 2 | y - 7.5 | Product | Square |
|---|---|---|---|
| -2 | -3.5 | 7 | 4 |
| -1 | -0.5 | 0.5 | 1 |
| 1 | 0.5 | 0.5 | 1 |
| 2 | 3.5 | 7 | 4 |

Slope = 15 / 10 = **1.5** per day.

## Self-check

- Deviations of x and of y each add to 0.
- Second formula: slope = (n x sum(xy) - sum x x sum y) / (n x sum(x^2) - (sum x)^2). Example 2: sums x 8, y 30, xy 75, x^2 26: (300 - 240) / (104 - 64) = 60 / 40 = 1.5.
- Rows before + after + ignored = all rows.
- The sign matches the visible trend of that side.
