# Calculation: outcome gaps

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

One row per rating: respondent, segment, outcome, importance, satisfaction (both 1-5; decimals allowed). Minimum answers M: default 5 (house rule). Spell segment and outcome names the same way each time.

- A row with a blank importance or satisfaction is skipped and counted. Skip it before the other checks.
- Stop and ask if a rating is not a number or is outside 1-5, if one respondent rates the same outcome twice in the same segment (complete rows), or if no complete rating exists.
- Over about 30 rows use a spreadsheet.

## Steps

1. Group complete rows by segment + outcome; n = rows in the group.
2. Importance = mean of importance; satisfaction = mean of satisfaction, over the same rows.
3. Gap = importance - satisfaction, from unrounded means. It may be negative.
4. Weak when n is under M: do not rank it.
5. Order: groups that are not weak first, then weak ones; within each, largest gap first; ties by segment name.
6. Show means and gap with 2 decimals (gap with its sign), n, "WEAK: do not rank" where needed, and the number of skipped rows.

## Spreadsheet

Respondent, segment, outcome, importance, satisfaction in A-E; segment in J2, outcome in K2. COUNTIFS ignores capitals.
- n `=COUNTIFS(B:B,J2,C:C,K2,D:D,"<>",E:E,"<>")`
- Importance `=AVERAGEIFS(D:D,B:B,J2,C:C,K2,D:D,"<>",E:E,"<>")`
- Satisfaction `=AVERAGEIFS(E:E,B:B,J2,C:C,K2,D:D,"<>",E:E,"<>")`
- Duplicate, F2 `=IF(AND(D2<>"",E2<>"",COUNTIFS(A:A,A2,B:B,B2,C:C,C2,D:D,"<>",E:E,"<>")>1),"DUPLICATE","")`
- Range, G2 `=IF(OR(D2="",E2=""),"skipped",IF(AND(ISNUMBER(D2),ISNUMBER(E2),D2>=1,D2<=5,E2>=1,E2<=5),"","ERROR"))`

## Worked example (outcome "find", M 5)

Segment big, five people (importance, satisfaction): (5,2), (4,2), (5,3), (5,1), (4,3). Segment small: (5,1) and (blank,1).

- big: importance (5+4+5+5+4) / 5 = 23 / 5 = 4.60. Satisfaction (2+2+3+1+3) / 5 = 11 / 5 = 2.20. Gap = **+2.40**, n = 5, not weak.
- small: importance 5.00, satisfaction 1.00, gap +4.00, n = 1, **WEAK: do not rank**.
- Skipped rows: 1.

| Order | Segment | Importance | Satisfaction | Gap | n |
|---|---|---|---|---|---|
| 1 | big | 4.60 | 2.20 | +2.40 | 5 |
| - | small | 5.00 | 1.00 | +4.00 | 1, weak |

The larger gap is last because it rests on one answer.

## Self-check

- Second way: the mean of each person's own difference equals the gap: (3 + 2 + 2 + 4 + 1) / 5 = 12 / 5 = 2.4.
- Sum of n + skipped = all rows (5 + 1 + 1 = 7).
- Means lie in 1-5; gaps lie in -4 to +4. Mean x n = the sum of ratings.
- Treat the gap as a ranking, not a measurement.
