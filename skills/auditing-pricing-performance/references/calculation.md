# Price audit by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Up to about 30 deals: work in a table. Over that, use the spreadsheet formulas.

## Inputs
One row per deal: deal, segment, list, paid, outcome, cycle_days (optional).
- list and paid: same currency, same yearly basis. list must be above 0; paid must be 0 or more.
- outcome: exactly won, lost or open. Anything else: stop and ask.
- A won deal with no paid price is an error: ask. Paid is ignored for lost and open deals.
- cycle_days blank: leave that deal out of the cycle median only.
- Outlier gap: 0.15 (15 percentage points) unless the founder sets another.
- No rows: stop.

## Steps, for each segment in alphabetical order
1. won = won rows. closed = won + lost rows. Open rows count in neither.
2. No won deals: report "no won deals (N closed)" and go to the next segment.
3. discount of each won deal = 1 - paid / list.
4. realization = sum of paid / sum of list, won deals only. This is not the average of the discounts.
5. median discount: sort; middle value, or the mean of the two middle values.
6. smallest and largest discount.
7. over_half = number of discounts strictly above 50%.
8. outlier: distance between discount and median strictly greater than the gap. Exactly equal to the gap is not an outlier.
9. median cycle = median of cycle_days of won deals that have one.
10. Fewer than 8 won deals: write "read the list, not the statistics".

Round only when showing: whole percent, whole days.

## Spreadsheet
Columns A deal, B segment, C list, D paid, E outcome, F cycle_days; data in rows 2-500; segment name in J2.
- G2 (discount): `=IF(E2="won",1-D2/C2,"")`, fill down.
- won: `=COUNTIFS(B:B,J2,E:E,"won")`; closed: that + `COUNTIFS(B:B,J2,E:E,"lost")`.
- realization: `=SUMIFS(D:D,B:B,J2,E:E,"won")/SUMIFS(C:C,B:B,J2,E:E,"won")`
- median: `=MEDIAN(FILTER(G2:G500,(B2:B500=J2)*(E2:E500="won")))`. MIN and MAX work the same way.
- over half: `=COUNTIFS(B:B,J2,E:E,"won",G:G,">0.5")`
- outlier flag, segment median in K2, fill down: `=AND(B2=J$2,E2="won",ABS(N(G2)-K$2)>0.15+0.000000001)`

## Worked example
Segment s, every list price 100: a won 90 (30 days), b won 80 (20), c won 40 (40), d lost, e open.
- won 3, closed 4. Discounts 10%, 20%, 60%.
- realization = (90 + 80 + 40) / 300 = 70%. Median 20%, range 10% to 60%, over half 1. Median cycle 30.
- Distances from the median: 10, 0 and 40 points. Outlier: c. Three won is below 8, so read the list.

## Self-check
- Sum of (list x discount) + sum of paid = sum of list: 10 + 20 + 60 + 210 = 300.
- Realization lies between 1 - largest and 1 - smallest discount (40% and 90%).
- Won + lost + open = rows in the segment. A negative discount means paid above list: confirm it is not a unit mistake.
