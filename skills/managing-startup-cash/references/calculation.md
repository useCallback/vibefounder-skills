# Cash shocks and maturity ladder by hand

Use either part or both. With neither there is nothing to calculate.

## Inputs
**Shocks:** opening `cash` (zero or more); monthly `receipts` and `costs`, the same number of months, no negatives. Each shock has a name, `client_share` (0 to 1) and either `lost_from_month` (1 or more) or `delay_months` (1 or more). If both are given, use lost. Whole months only: drop any decimal part.
**Ladder:** `cash`, `liquid_floor`, `tranche` (above zero), `every_months` (1 or more, whole), `max_months` (1 or more).
Missing number: ask. Do not assume a client's share.

## Timeline steps
1. Balance = previous balance + receipts − costs, month by month, from opening cash.
2. Lowest = the smallest of opening cash and all month-end balances.
3. First negative month = first month with a balance below 0 (0 is not negative), or none.

## Shock steps (change receipts only, then repeat the timeline)
- **Lost from month k:** months before k unchanged; from k on, receipts × (1 − share).
- **Delayed k months:** month m receipts = own receipts × (1 − share) + (receipts of month m − k) × share. For the first k months the second part is 0. Money pushed past the last month is not counted.

## Ladder steps
1. Cash below the floor: stop, there is nothing to ladder.
2. Left = cash − floor. Month = every_months.
3. While left is above 0.005 and month ≤ max_months: tranche amount = smaller of tranche and left; record month and amount; left = left − amount; month = month + every_months.
4. Kept liquid = floor + left. Anything that would mature beyond max_months stays liquid.

## Rounding and limits
Money to 2 decimals at the end. Month-end balances only; mid-month dips are not shown. Over ~15 months or 4 shocks use a spreadsheet: months in rows, B receipts, C costs, D `=D1+B2-C2`; lost `=B2*(1-share)`; delayed by 2 `=B4*(1-share)+B2*share` in the third month row.

## Worked example: shocks
Cash 50, receipts 90 and costs 100 for 4 months, client share 0.5.

| Case | Receipts | Month-end balances | Lowest | First negative |
|---|---|---|---|---|
| Base | 90, 90, 90, 90 | 40, 30, 20, 10 | 10 | none |
| Late 2 months | 45, 45, 90, 90 | −5, −60, −70, −80 | −80 | 1 |
| Lost from 2 | 90, 45, 45, 45 | 40, −15, −70, −125 | −125 | 2 |

Late case: month 1 = 90 × 0.5 = 45; month 3 = 45 + month 1's 45 = 90.

## Worked example: ladder
Cash 5,000,000, floor 1,000,000, tranche 500,000 every 3 months.
- Max 24: left 4,000,000 gives 8 tranches at months 3, 6, … 24. Kept liquid 1,000,000.
- Max 12: tranches at 3, 6, 9, 12 = 2,000,000. Kept liquid 1,000,000 + 2,000,000 = 3,000,000.

## Self-check
- Last balance = opening cash + total receipts − total costs.
- Lost case: total receipts fall by share × receipts from month k on.
- Delayed case: total falls by share × the last k months' receipts.
- Tranches + kept liquid = ladder cash.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
