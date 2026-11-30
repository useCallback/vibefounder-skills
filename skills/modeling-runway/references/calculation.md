# Runway and default-alive test by hand

## Inputs
- `as_of` date; `cash`; `monthly_revenue`; `monthly_expenses` (exclude cost of revenue when the margin is below 1). All zero or more, required.
- `monthly_revenue_growth` g (above −1; missing means 0). `gross_margin` (0 to 1; missing means 1). `fundraise_months` (whole; missing means 6).
- `fx_expense_share` (0 to 1) and `fx_shock` (zero or more); missing means 0.
Expenses stay constant, no new funding. Anything beyond 120 months is not modeled.

## Cases to run
| Case | Revenue | Expenses E | Growth |
|---|---|---|---|
| as_stated | as given | as given | g |
| zero_growth | as given | as given | smaller of g and 0 |
| half_growth_plus_10pct_costs | as given | E × 1.1 | g ÷ 2 if g > 0, else g |
| fx_shock (only if share and shock are above 0) | as given | E × (1 + share × shock) | g |

## Steps
1. Net burn = E − revenue × margin. Simple runway = cash ÷ net burn, 1 decimal (blank if net burn is 0 or less).
2. For each case let M = revenue × margin, C = cash, and G(n) = ((1 + g)^n − 1) ÷ g. If g = 0, G(n) = n.
   **Cash after n months = C − n × E + M × G(n).**
3. If M ≥ E: alive now; months to break-even 0; lowest cash = C.
4. Break-even month: smallest n with M × (1 + g)^n ≥ E. Start from n = ln(E ÷ M) ÷ ln(1 + g), rounded up, then test n and n − 1. There is none if g ≤ 0 or M = 0. It counts only if n ≤ 119.
5. If cash after n is 0 or more: **default alive**, break-even n, lowest cash = cash after n.
6. Otherwise **default dead**. Cash-out month k = first month with cash after k below 0. With g = 0: whole part of C ÷ burn, plus 1. Otherwise build the table near that point. Lowest cash = cash after k. No k within 120: report no cash-out month; lowest cash = cash after 120.
7. Cash out happens during calendar month = as_of month + (k − 1). Start raising or cutting by the 1st of as_of month + (k − 1 − fundraise_months); if negative use the 1st of the as_of month.

## What flips the answer (as_stated)
- **Maximum monthly expenses at current growth:** g ≤ 0: M. Otherwise the smallest value of (C + M × G(n)) ÷ n for n = 1 to 119, and not above M × (1 + g)^119.
- **Minimum growth at current costs:** M ≥ E: 0. Otherwise try g = 100%: if the maximum expenses there are below E, growth alone is not enough. Else halve: low 0, high 1; test the middle; if maximum expenses at that growth ≥ E, high = middle, else low = middle. 14 rounds give 0.0001. Report high to 4 decimals.

Use a spreadsheet for these two (Google Sheets or Excel): B1 cash, B2 M, B3 g, B4 E. A7 `=SEQUENCE(119)`; B7 `=IF($B$3=0,$B$2,($B$1+$B$2*((1+$B$3)^A7-1)/$B$3)/A7)` filled to row 125; result `=IF(B3<=0,B2,MIN(MIN(B7:B125),B2*(1+B3)^119))`. For the growth, use Goal Seek or try values of B3 until the result is just at or above E.

## Rounding
Money 2 decimals at the end; growth 4.

## Worked example 1: default dead
As of 2026-12-01, cash 1,000,000, revenue 20,000, expenses 120,000, g 8%, margin 1, 6 months, fx share 0.5, shock 10%.
- Net burn 100,000; simple runway 10.0.
- as_stated: n = ln 6 ÷ ln 1.08 = 23.28 → 24. G(24) = 66.764759; cash = 1,000,000 − 2,880,000 + 1,335,295 = −544,705: dead. G(11) = 16.645487: 12,909.75. G(12) = 18.977126: −60,457.47. Cash out month 12 = 2027-11; start by 2027-05-01.
- zero_growth: 1,000,000 ÷ 100,000 = 10 → month 11 (2027-10), lowest −100,000, start by 2027-04-01.
- half growth, E 132,000, 4%: G(9) = 10.582795: 23,655.91. G(10) = 12.006107: −79,877.86. Month 10 (2027-09), start by 2027-03-01.
- fx: E = 120,000 × 1.05 = 126,000: after 10: 29,731.25; after 11: −53,090.25. Month 11 (2027-10).
- Max expenses: n = 20: 95,761.96; **n = 21: (1,000,000 + 20,000 × 50.422921) ÷ 21 = 95,640.88**; n = 22: 95,869.78. Answer 95,640.88.
- Min growth: at 12.86% the maximum is 119,948.61 (below 120,000); at 12.87% it is 119,991.79; at 12.88% it is above 120,000. The edge is just above 12.87%, reported as 0.1287.

## Worked example 2: default alive
Cash 500,000, revenue 50,000, expenses 100,000, g 10%. n = ln 2 ÷ ln 1.1 = 7.27 → 8. G(8) = 11.435888. Cash = 500,000 − 800,000 + 571,794.41 = 271,794.41: alive, break-even 8. Max expenses 129,687.12 (n = 11). Min growth 0.0415.

## Self-check
- Recompute one cash-out case month by month with a table; it must match the formula.
- Maximum expenses is at or above E exactly when the answer is alive.
- Alive at the minimum growth plus 0.0001, dead at minus 0.0001. The last digit may differ by 1.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
