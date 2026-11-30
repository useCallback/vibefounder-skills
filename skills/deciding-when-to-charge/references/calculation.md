# Generosity against growth by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Inputs
- revenue: run rate today at full price, above 0. Its period (week or month; month is the default) matters only for the cash check.
- growth: % per WEEK at full price, above 0. factor: share of revenue kept if generous, above 0 and at most 1.
- generous growth: % per week if generous, above -100. Not given: same as growth.
- weeks: whole, 1 or more; 104 if not given.
- cash and weekly cost: both or neither. Missing input: ask, never guess.

Write g and gg as fractions (5% = 0.05).

## Steps
1. Delay at equal growth = ln(1 / factor) / ln(1 + g), in weeks, 1 decimal.
2. Catch-up week:
   - gg > g: ln(1 / factor) / ln((1 + gg) / (1 + g)), whole week.
   - gg = g and factor = 1: 0.
   - otherwise: never at these rates.
3. After W weeks: full price = revenue x (1 + g)^W; generous = revenue x factor x (1 + gg)^W. Same period as revenue.
4. Cash check, once per path. Weekly revenue R = revenue x 12 / 52 for a monthly figure, unchanged for a weekly one. Generous path: R x factor and gg.
   - Week w collects R x (1 + growth)^w, w from 1. Cash(w) = cash(w-1) + collected - weekly cost.
   - Lowest cash = smallest value including the start (week 0). On a tie, the earliest week.
   - Below 0: "RUNS OUT".

Closed form for step 4, growth above 0:
- x = ln(cost / R) / ln(1 + growth). Low week n = x rounded up, minus 1. Below 0: use 0. Above W: use W.
- Lowest = cash + R x (1 + growth) x ((1 + growth)^n - 1) / growth - cost x n. With n = 0 it is the starting cash.
- Growth 0: the low is at week W if R < cost: cash + W x (R - cost). Otherwise week 0.
- Negative growth: the low is at week 0 or week W, whichever is smaller. Collected by week W uses the same formula.

Spreadsheet: `=LN(1/f)/LN(1+g)`, `=LN(1/f)/LN((1+gg)/(1+g))`. Cash table: A2 down = 1, 2, 3 ...; B2 `=R*(1+g)^A2-cost`; C2 `=cash+B2`; C3 `=C2+B3`; lowest `=MIN(cash,C2:C105)`. Replace the words with cell references.

## Worked example
Revenue 1,000 a month, 5%, factor 0.5, generous 6%, 104 weeks, cash 200,000, cost 4,000 a week.
- Delay: 0.693147 / 0.048790 = 14.2 weeks.
- Catch-up: 0.693147 / ln(1.06/1.05) = 0.693147 / 0.0094787 = 73.1, so week 73.
- After 104: 1,000 x 1.05^104 = 159,841. 500 x 1.06^104 = 214,181.
- R = 1,000 x 12 / 52 = 230.769.
- Full price: ln(4,000/230.769) / ln(1.05) = 2.85263 / 0.048790 = 58.5, up to 59, minus 1 = week 58. Lowest 45,260.
- Generous: R 115.385; ln(34.6667) / ln(1.06) = 3.54578 / 0.0582689 = 60.9, up to 61, minus 1 = week 60. Lowest 25,206.
Small case: cash 100, cost 60, weekly revenue 25, growth 0, 2 weeks: 65, then 30. Lowest 30 in week 2.

## Self-check
- At the exact catch-up week both paths are equal: 0.5 x 1.06^73.1 and 1.05^73.1.
- After the delay, factor x (1 + g)^delay = 1.
- At the low week revenue is below cost; the week after, at or above it (unless the low is at week W). If not, the low week is wrong.
- Powers are sensitive: keep 6 digits, or use a spreadsheet, before quoting money.
