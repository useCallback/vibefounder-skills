# Rebuild cash dip: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs (one currency)

- Cash; monthly revenue now; monthly costs during the rebuild, including serving customers.
- Revenue loss % (0 to 100); months over which it falls (K); rebuild months; buffer months.
- All 0 or more. Months are whole; K and rebuild at least 1. Missing: ask. No new revenue is assumed.

## Steps

1. Months needed N = rebuild + buffer.
2. For each month m = 1 to N: share lost = (loss% / 100) x smaller of m/K and 1.
   Revenue = R x (1 - share lost). Cash = previous cash + revenue - costs. Cash is measured at month end.
3. Record cash at the end of the rebuild month and at month N.
4. Cash-out month = first month with cash below 0 (exactly 0 is not out). Survives = none found.
5. Full loss now: worst burn = costs - R x (1 - loss%/100). Months = cash / worst burn, 1 decimal. Worst burn 0 or less: no value.
Round money to 2 decimals at the end only.

## Closed form (no table needed)

- S(m) = m x (m + 1) / (2K) if m <= K; otherwise (K + 1)/2 + (m - K).
- Cash(m) = cash + R x (m - L x S(m)) - costs x m, with L = loss%/100.
- Revenue never rises and starting cash is 0 or more, so the path bends only downwards: if Cash(N) is 0 or more, cash was never negative. If it is below 0, find the first m where Cash(m) < 0: test a middle month and halve the range.

## Spreadsheet

Row per month, A = month number: revenue `=R*(1-L*MIN(A2/K,1))`; cash `=previous+revenue-costs`. Use it over about 30 months.

## Worked example

Cash 1,200,000; revenue 50,000; costs 90,000; loss 60% over 6; rebuild 12; buffer 6. N = 18.

| Month | Revenue | Net | Cash |
|---|---|---|---|
| 1 | 45,000 | -45,000 | 1,155,000 |
| 2 | 40,000 | -50,000 | 1,105,000 |
| 3 | 35,000 | -55,000 | 1,050,000 |
| 4 | 30,000 | -60,000 | 990,000 |
| 5 | 25,000 | -65,000 | 925,000 |
| 6 | 20,000 | -70,000 | 855,000 |
| 12 | 20,000 | -70,000 | 855,000 - 6 x 70,000 = 435,000 |
| 18 | 20,000 | -70,000 | 435,000 - 6 x 70,000 = 15,000 |

- Second way: S(18) = 3.5 + 12 = 15.5; 18 - 0.6 x 15.5 = 8.7; 1,200,000 + 435,000 - 1,620,000 = 15,000.
- Survives. Full loss now: 1,200,000 / (90,000 - 20,000) = 17.1 months.
Example 2: cash 50, revenue 10, costs 20, loss 100% over 2, rebuild 3, buffer 1. Cash 35, 15, -5, -25. Out in month 3; full loss now 50 / 20 = 2.5.

## Self-check

Table and closed form agree. Cash at end = cash + total revenue - costs x N. Run the base and worse cases.
