# Sales capacity by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Up to about 5 reps x 12 months: a table. More: the spreadsheet.

## Inputs
- start (YYYY-MM), months (whole, 1 to 60), target (0 or more).
- annual productivity: observed new contract value per fully ramped rep, 0 or more. sales cycle in months: 0 or more.
- ramp curve: share of full output (0 to 1) in months 1, 2, ... after joining; full output after the list ends.
- annual attrition: 0 to 0.99. span: reps per manager, 1 or more.
- reps, at least one: name, start month, optional end = last month worked (not before start).
Missing: ask. No ramped seller yet: use founder results and call them an upper limit.

## Steps, for every plan month and every rep
1. Skip the rep before the start month or after the end month.
2. k = months since joining (0 in the first month). share = value number k + 1 of the ramp curve, or 1 once the list is used up.
3. keep = 1 if an end month is given. Otherwise (1 - attrition)^(M / 12), M = months since the LATER of plan start and the rep's start.
4. Rep capacity = share x keep x productivity / 12. The rep is ramped when k is at or above the length of the curve.
5. Month capacity = sum over reps. Total capacity = sum of months (do not round inside).
6. No-ramp, no-attrition figure = number of active rep-months x productivity / 12.
7. Unsupported gap = larger of 0 and (target - total).
8. Managers at peak = largest number of reps active in any month / span, rounded UP.
9. Warnings:
   - curve length below the sales cycle: "ramp is shorter than the sales cycle: lengthen it"
   - last month has reps and fewer than 60% are ramped: "under 3 in 5 reps fully ramped at the end: managers will be stretched"
Show whole units.

## Spreadsheet
Row 1 from D1: plan months 1, 2, 3 ... Rep rows from row 2: B start as plan month number (before the plan: 0 or negative), C end (blank = none).
On sheet S: attrition A1, productivity A2, ramp curve in B1:B4 (change the range to its length).
D2: `=IF(OR(D$1<$B2,AND($C2<>"",D$1>$C2)),0,IF(D$1-$B2<ROWS(S!$B$1:$B$4),INDEX(S!$B$1:$B$4,D$1-$B2+1),1)*IF($C2<>"",1,(1-S!$A$1)^((D$1-MAX($B2,1))/12))*S!$A$2/12)`

## Worked example
Start 2027-01, 12 months, target 2,000,000, productivity 1,200,000 (100,000 a month), cycle 4, ramp 0, 0, 0.5, 0.5, attrition 0, span 6. A started 2026-01; B starts 2027-07.
- A: ramped all year: 12 x 100,000 = 1,200,000.
- B: Jul 0, Aug 0, Sep 50,000, Oct 50,000, Nov 100,000, Dec 100,000 = 300,000.
- Capacity 1,500,000. Gap 500,000. No-ramp figure 18 rep-months x 100,000 = 1,800,000. Managers 2 / 6, so 1. No warnings.
With attrition 25%, September: A 0.75^(8/12) x 100,000 = 82,548; B 0.5 x 0.75^(2/12) x 100,000 = 47,659; month 130,207. Year 1,329,117; gap 670,883.
Seven reps from 2025-01, all ending 2027-06, no attrition: 7 x 600,000 = 4,200,000; managers 7 / 6, so 2.

## Self-check
- Total is never above the no-ramp figure. Sum of months = total (within rounding).
- One ramped rep, no end, over 12 months = monthly x attrition / (1 - (1 - attrition)^(1/12)): at 50%, 100,000 x 0.5 / (1 - 0.5^(1/12)) = about 890,812.
- Total capacity + gap is at least the target.
