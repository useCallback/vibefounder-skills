# Commission by month: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs (one currency)

- Monthly rep cost = salary + employer-paid benefits and taxes. Rate 0 to 1 (20% = 0.2).
- Period: `year` (default; the rep covers cost accumulated since month 1) or `month` (cost resets).
- Scenarios, at least one: collected cash per month. Optional signed value per month, same number of months.
- All 0 or more. Missing month: ask; use 0 only if confirmed. Rate above 1, or unequal months: error.
- Over about 30 months in total, use the spreadsheet. No clawback, draw, cap or tax.

## Monthly recovery

Payout = larger of 0 and (collected - cost), x rate, 2 decimals.

## Year-to-date recovery, for month i

1. Total = collected so far. Earned = larger of 0 and (total - cost x i), x rate.
2. Payout = larger of 0 and (earned - paid so far). Add it to paid. A slow month never takes money back.
   Closed form: payout = earned above the highest earlier earned.
3. Show payouts with 2 decimals; carry full precision inside.

## Totals

- Total payout = sum of shown payouts. Collected = sum.
- Cash left = collected - cost x months - total payout.
- Total rep cost % = 100 x (cost x months + total payout) / collected, 1 decimal; none if collected is 0.

## If paid on signature

Run the same rule on signed value. Keep a running sum of (signature payout - cash payout); the extra cash advanced is its largest value, at least 0.

## Spreadsheet

A month number 1, 2, ...; B collected; cost `$H$1`; rate `$H$2`; rows from 2.
- Earned C `=MAX(0,SUM(B$2:B2)-$H$1*A2)*$H$2`. Payout D2 `=C2`; D3 `=MAX(0,C3-MAX(C$2:C2))`.
- Monthly: `=ROUND(MAX(0,B2-$H$1)*$H$2,2)`.
- Signature: repeat on a second sheet with signed value in B. Advance per row `=SUM(Sheet2!D$2:D2)-SUM(D$2:D2)`; worst = larger of 0 and the largest advance.

## Worked example

Cost 10,000; rate 0.2; collected 0, 15,000, 30,000; signed 40,000, 5,000, 0.

| Month | Total | Cost so far | Earned | Payout | Signed total | Earned | Payout |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 10,000 | 0 | 0 | 40,000 | 6,000 | 6,000 |
| 2 | 15,000 | 20,000 | 0 | 0 | 45,000 | 5,000 | 0 |
| 3 | 45,000 | 30,000 | 3,000 | 3,000 | 45,000 | 3,000 | 0 |

- Total 3,000. Cash left 45,000 - 30,000 - 3,000 = 12,000. Cost 33,000 / 45,000 = 73.3%.
- Differences 6,000, 0, -3,000; running 6,000, 6,000, 3,000. Extra advanced 6,000.
Monthly reset: 0, 1,000, 4,000 = 5,000; cash left 10,000; 35,000 / 45,000 = 77.8%. Signature: 6,000, 0, 0; advanced 6,000.
No double pay: collected 20,000, 0, 20,000 earns 2,000, 0, 2,000, so pays 2,000, 0, 0.

## Self-check

Year-to-date total = highest earned in any month. Payout + rep cost + cash left = collected. Monthly-reset total is never below year-to-date. Commission and wage law varies.
