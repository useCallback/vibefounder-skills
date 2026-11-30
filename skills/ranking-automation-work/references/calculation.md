# Calculation: minutes saved per operation

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

One row per operation: operation, count (0 or more), minutes each (0 or more), automatable share (0 to 1). Top: default 20, at least 1.

Stop and ask if there are no rows, a number is missing or not a finite number, a value is out of range, or an operation name appears twice. A blank share stops the ranking: ask for it, or ask the founder for a guess marked as guessed. Over about 30 operations use a spreadsheet.

## Steps

1. Handled = count x minutes.
2. Saved = handled x automatable share.
3. Sort by saved, largest first; ties by operation name in alphabetical order.
4. Show the top rows: saved minutes of handled minutes.
5. Total = handled minutes over ALL operations, not only the rows shown.
6. State that saved minutes are an upper estimate: review time is not subtracted.

Minutes are for the period of the counts; name the period. No rounding is fixed: show whole minutes, or 1 decimal when needed.

## Spreadsheet

Operation, count, minutes, share in A-D, row 2 on.
- Valid, E2 `=IF(AND(COUNT(B2:D2)=3,B2>=0,C2>=0,D2>=0,D2<=1,COUNTIF(A:A,A2)=1),"ok","FIX")`
- Handled, F2 `=B2*C2`
- Saved, G2 `=F2*D2`
- Total `=SUM(F2:F2000)`
- Sort the rows by G from Z to A, then by A from A to Z. Fix every FIX first.

## Worked example 1

| Operation | Count | Minutes | Share | Handled | Saved |
|---|---|---|---|---|---|
| reset | 100 | 2 | 0.9 | 100 x 2 = 200 | 200 x 0.9 = 180 |
| migrate | 20 | 30 | 0.5 | 20 x 30 = 600 | 600 x 0.5 = 300 |

Ranking: **1. migrate, 300 saved of 600 handled; 2. reset, 180 saved of 200 handled**. All operations: 800 handled minutes. The rarer operation wins because time, not count, is ranked.

## Worked example 2

One operation x: count 1, minutes 1, share 1. Handled 1, saved 1, total 1. A share of 1.2 is out of range: stop.

## Self-check

- Multiply in another order: count x share x minutes = saved (100 x 0.9 x 2 = 180).
- Saved <= handled for every row; saved / handled returns the share when handled is not 0.
- Total saved <= total handled (480 <= 800); weighted share 480 / 800 = 60%, between the lowest and highest share.
- Handled minutes over the period should not exceed the staff time that existed. If they do, the minutes or counts are wrong: ask.
