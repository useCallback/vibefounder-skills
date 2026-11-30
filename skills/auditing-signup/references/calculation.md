# Calculation: signup completion

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

One row per segment of ONE split (channel, device or browser): segment, started, completed (whole numbers). Rows must not overlap, or the total is wrong; make a separate table for each split. Alert level: default 70%; must be above 0 and at most 100%.

Stop and ask if there are no rows, a count is missing or not a whole number, or completed is negative or above started.

## Steps

1. Add a TOTAL row: sum of started, sum of completed. Never average the rates.
2. Rate = completed / started. If started is 0, write "no data"; no alert.
3. Below alert when started is above 0 and the unrounded rate is below the alert level. Exactly 70% is not below.
4. Thin when started is under 30 (house rule). This applies to TOTAL and to "no data" rows too.
5. Show completed/started = rate with 1 decimal, then the flags.

## Spreadsheet (over about 30 rows)

Segment, started, completed in A, B, C; alert level 0.7 in G1.
- D2 `=IF(B2=0,"no data",C2/B2)`
- E2 `=IF(B2=0,"",IF(C2/B2<$G$1,"BELOW",""))`
- F2 `=IF(B2<30,"thin","")`
- Total started `=SUM(B2:B100)`, total completed `=SUM(C2:C100)`, then the same three formulas.

## Worked example 1 (alert 70%)

| Segment | Completed / started | Rate | Flags |
|---|---|---|---|
| mobile | 60/100 | 60.0% | BELOW 70% |
| desktop | 90/100 | 90.0% | |
| tablet | 7/10 | 70.0% | thin (exactly 70% is not below) |
| TOTAL | 157/210 | 74.8% | |

TOTAL: 60 + 90 + 7 = 157; 100 + 100 + 10 = 210; 157 / 210 = 0.74762.

## Worked example 2

One segment x, 5 of 10: 50.0%, BELOW 70%, thin. TOTAL is the same row. One segment with 0 of 0: "no data", thin, no alert.

## Self-check

- Reverse: rate x started = completed.
- The total rate lies between the lowest and highest segment rates.
- Drop-offs (started - completed) over segments add to the total drop-offs: 40 + 10 + 3 = 53 = 210 - 157.
- The total rate equals the segment rates weighted by their share of started.
