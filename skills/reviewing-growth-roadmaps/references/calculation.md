# Test size and ranking by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Part 1: can this test finish?
Inputs:
- baseline rate p1 (0 to 1). lift: relative (0.2 takes 9% to 10.8%), not 0. p2 = p1 x (1 + lift). Both strictly between 0 and 1.
- weekly: people who ENTER the test per week, all arms together, above 0. arms: 2 or more (2 if not given).
- power 0.8, significance alpha 0.05, two-sided, unless given; each between 0 and 1.
Baseline or weekly unknown: ask. Do not guess.

Steps:
1. m = (p1 + p2) / 2.
2. za = z value for 1 - alpha/2; zb = z value for power. From the table or `=NORM.S.INV(x)`.
3. A = za x sqrt(2 x m x (1 - m)) + zb x sqrt(p1 x (1 - p1) + p2 x (1 - p2)).
4. Per arm = A^2 / (p1 - p2)^2, rounded UP.
5. Total = per arm x arms. Weeks = total / weekly (1 decimal).
6. Weeks at or below 30 / 7 (4.29, unrounded): an A/B test is feasible. Above: use a pre/post read at 24 hours, 7 and 28 days, or just decide.

z values: 0.80 = 0.841621; 0.90 = 1.281552; 0.95 = 1.644854; 0.975 = 1.959964; 0.995 = 2.575829.
Spreadsheet, p1 in B1, p2 in B2, m in B3, alpha in B4, power in B5:
`=ROUNDUP((NORM.S.INV(1-B4/2)*SQRT(2*B3*(1-B3))+NORM.S.INV(B5)*SQRT(B1*(1-B1)+B2*(1-B2)))^2/(B1-B2)^2,0)`
With more than two arms the per-arm size is the same; there is no correction for many comparisons.

### Worked example
Baseline 10%, lift 0.2, 1,500 a week.
- p2 = 0.12, m = 0.11.
- sqrt(2 x 0.11 x 0.89) = sqrt(0.1958) = 0.442493; x 1.959964 = 0.867270.
- sqrt(0.09 + 0.1056) = sqrt(0.1956) = 0.442267; x 0.841621 = 0.372221.
- A = 1.239491, squared 1.536338, / 0.0004 = 3,840.8, so 3,841 per arm, 7,682 total.
- 7,682 / 1,500 = 5.1 weeks: over a month.
Second: baseline 9%, same lift and traffic: 4,321 per arm, 8,642 total, 5.8 weeks.

### Self-check
- Quick second way: 16 x m x (1 - m) / (p2 - p1)^2 = 16 x 0.0979 / 0.0004 = 3,916. Within about 5% at 80% power and 5% alpha; a larger gap means a slip.
- Halving the lift needs roughly four times the people.

## Part 2: rank items
Per item: name, weekly entrants (0 or more), from and to (rates as fractions), margin = retained gross margin per extra completion,
cost, confidence (0 to 1), weeks (above 0). Missing: ask.
Net = weekly entrants x (to - from) x margin x weeks x confidence - cost. Sort highest first; whole units with a sign.
Cost is not multiplied by confidence: it is spent either way.
Spreadsheet: `=B2*(D2-C2)*E2*G2*F2-H2` (B entrants, C from, D to, E margin, F confidence, G weeks, H cost).

### Worked example
- fix: 100 entrants x (0.18 - 0.09) x 10 margin x 10 weeks x 0.5 = 450; - 100 cost = +350.
- new: 1 x (1 - 0) x 1 x 1 x 1 - 0 = +1. Order: fix, new.

### Self-check
- Breakeven confidence = cost / (value at confidence 1): 100 / 900 = 11%. Put it back: net 0.
- A "to" at or below "from" cannot give a positive net.
