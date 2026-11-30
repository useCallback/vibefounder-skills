# Calculation: waiting time per stage

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

A table: item, then at least two stage dates in order (YYYY-MM-DD). Blank = unknown. Ignore fully empty rows; missing cells at the end are blanks.

Stop and ask if there are fewer than two stage columns, a date is not real, a row has more cells than the header, or a row's known dates go backwards (compare across blanks too; equal dates are fine). Over about 30 items use a spreadsheet.

## Steps

1. Stage pairs: each stage to the next, for example pain -> built, built -> reviewed.
2. For each item and pair with both dates: wait = later date - earlier date, in calendar days. Same month: subtract the day numbers. Otherwise: days left in the first month + full months between + day number in the last month.
3. If either date is blank, leave that pair out and add 1 to "left out". Never spread a gap over neighbouring stages.
4. Stop if no pair is complete for any item.
5. Per pair: total = sum of waits; n = number of waits; median = middle wait (two middles: their average); longest = largest wait with its item (a tie shows the item last in alphabetical order).
6. Grand total = sum of all pair totals. Share = total / grand total, whole percent; "n/a" if the grand total is 0. A pair with n = 0 has total 0, no median, no longest.
7. Rank by total, largest first; ties keep stage order.
8. If anything was left out, report the number and say that totals compare fairly only when n is similar.

## Spreadsheet

Item in A, dates in B, C, D (row 2 on), waits in G, H:
- G2 `=IF(AND(B2<>"",C2<>""),C2-B2,"")`, H2 `=IF(AND(C2<>"",D2<>""),D2-C2,"")`
- Backwards check, I2 `=IF(OR(AND(C2<>"",C2<MAX(B2:B2)),AND(D2<>"",D2<MAX(B2:C2))),"BACKWARDS","")`
- Total `=SUM(G2:G200)`, n `=COUNT(G2:G200)`, median `=IF(COUNT(G2:G200)=0,"",MEDIAN(G2:G200))`, longest `=IF(COUNT(G2:G200)=0,"",MAX(G2:G200))`
- Left out, per pair `=COUNTA(A2:A200)-COUNT(G2:G200)` (give every item a name).

## Worked example

| Item | pain | built | reviewed | pain -> built | built -> reviewed |
|---|---|---|---|---|---|
| A | 2026-01-01 | 2026-01-03 | 2026-01-13 | 2 | 10 |
| B | 2026-01-01 | 2026-01-05 | blank | 4 | left out |
| C | 2026-01-28 | 2026-02-02 | 2026-02-06 | 3 + 2 = 5 | 4 |

- pain -> built: total 11, n 3, median 4, longest 5 (C), share 11/25 = 44%.
- built -> reviewed: total 14, n 2, median (4 + 10) / 2 = 7, longest 10 (A), share 14/25 = **56%**.
- Ranked: **built -> reviewed**, then pain -> built. Left out: 1. n differs (2 and 3): say so.

Error example: pain 2026-01-03, built blank, reviewed 2026-01-01 goes backwards: stop.

## Self-check

- Shares add to 100% (allow 1 for rounding).
- Sum of all n + left out = items x pairs (5 + 1 = 3 x 2).
- For an item with every date, its waits add to last date - first date (A: 2 + 10 = 12 days).
- Median <= longest; total <= n x longest.
