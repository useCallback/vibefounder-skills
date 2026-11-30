# Break-even ("ramen") revenue by hand

## Inputs (monthly, one currency)
- `living_costs`: real costs of all founders, including tax they must pay. Required.
- `fixed_costs`: required. `contribution_margin`: above 0, up to 1. Required.
- `outside_income`, `product_revenue`, `service_revenue`, `cash`: missing means 0; say so.
- `product_growth` per month, from −1 to 5; missing means 0. Service revenue stays flat. The margin applies to both.
Negative money inputs are errors.

## Steps
1. Need = living_costs + fixed_costs − outside_income.
2. Required revenue = need ÷ contribution_margin, never below 0.
3. Current revenue = product + service. Gap = required − current, never below 0.
4. Product share = product ÷ current (leave blank if current is 0).
5. Covered by product alone = product ≥ required.
6. Month table, from month 0 with today's product revenue:
   - Net = (product + service) × margin − need.
   - Net is 0 or more: **covered**; months until covered = this month number, cash lasts. Stop.
   - Otherwise cash = cash + net. Update the lowest cash.
   - Cash below 0: **runs out in month number + 1**. Stop. Exactly 0 is not below 0.
   - Product = product × (1 + growth). Next month.
7. After month 120 with neither result: write "no answer within 120 months".

## Shortcuts
- No growth and net negative: cash out month = whole part of (cash ÷ monthly shortfall) + 1.
- Over ~24 months use a spreadsheet: A month, B product `=B2*(1+g)`, C net `=(B2+service)*margin-need`, D cash `=D1+C2`. Read the first row with C ≥ 0 or D < 0, whichever is first.

## Rounding
Keep full precision in the table; show money to 2 decimals and product share to 4.

## Worked example 1: no growth
Living 4,000, fixed 2,000, margin 0.8, cash 30,000, product 3,000, service 1,500.
- Need 6,000. Required 6,000 ÷ 0.8 = 7,500. Current 4,500. Gap 3,000. Product share 0.6667.
- Net = 4,500 × 0.8 − 6,000 = −2,400 each month. 30,000 ÷ 2,400 = 12.5 → whole part 12, + 1 = month 13. Lowest cash 30,000 − 13 × 2,400 = −1,200. Cash does not last.

## Worked example 2: growth
Same costs and margin; cash 5,000, product 4,000 growing 20%, service 1,500. Required 7,500, gap 2,000.

| Month | Product | Net | Cash after |
|---|---|---|---|
| 0 | 4,000 | 5,500 × 0.8 − 6,000 = −1,600 | 3,400 |
| 1 | 4,800 | 6,300 × 0.8 − 6,000 = −960 | 2,440 |
| 2 | 5,760 | 7,260 × 0.8 − 6,000 = −192 | 2,248 |
| 3 | 6,912 | 8,412 × 0.8 − 6,000 = +729.60 | covered |

Months until covered: 3. Lowest cash 2,248. Cash lasts.

## Self-check
- Required revenue × margin = need.
- Starting cash plus the sum of the negative nets = lowest cash.
- At the covered month, product + service ≥ required; the month before, it is below.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
