# Venture-fit arithmetic by hand

Use one or more of the three blocks. With none, there is nothing to calculate.

## Inputs
- **Market:** `customers`, `share` (0 to 1), `uses_per_year`, `revenue_per_use`, `gross_margin` (0 to 1; missing means 1, say so).
- **Each fund:** `fund_size`, `check`, `post_money` (all above zero); `ownership_at_exit` (above 0, up to 1, after later dilution) or `retained` (above 0, up to 1, default 0.6, a house assumption); optional `band`, the fund's own range as two fractions, low then high, both 0 to 1.
- `target_multiple` (optional, above zero).
- **Payoff:** `exit`, `ownership` (0 to 1), `carry` (0 to 1), `partners` (above zero).
Any other missing number: ask. Negative numbers are errors.

## Steps
**Market**
1. Annual revenue = customers × share × uses_per_year × revenue_per_use.
2. Gross profit = annual revenue × gross_margin.
3. Passes the screen if gross profit ≥ 100,000,000.

**Each fund**
4. Ownership bought = check ÷ post_money. If it is 1 or more, stop: the check must be below post-money.
5. Ownership at exit = the given figure, else ownership bought × retained.
6. If ownership at exit is larger than ownership bought, note: "exceeds what this check buys; needs follow-on money or an earlier holding".
7. Required exit to return the fund = fund_size ÷ ownership at exit.
8. Inside band = low ≤ ownership bought ≤ high (ends included). Uses ownership bought, not at exit.
9. If `target_multiple` is given: value needed before dilution = post_money × target_multiple.

**Payoff**
10. Per partner, before tax and dilution = exit × ownership × carry ÷ partners.

## Rounding
Revenue, profit and payoff to 2 decimals; ownership percent to 2 decimals; required exit and value needed to whole units. Use unrounded ownership in step 7.

## Not modeled
Preferences, taxes, recycling, fees, time value.

## Worked example
- Market 40,000 customers, 10% share, 12 uses, 500 each, 80% margin: 40,000 × 0.1 = 4,000; × 12 = 48,000; × 500 = 24,000,000 revenue; × 0.8 = 19,200,000. Below 100,000,000: does not pass.
- Fund A: size 100M, check 5M, post 100M, ownership at exit 10%, band 10% to 30%. Bought 5 ÷ 100 = 5%. Required exit 100M ÷ 0.10 = 1,000,000,000. Not in band. Note applies (10% > 5%). With multiple 10: 100M × 10 = 1,000,000,000.
- Fund B: size 50M, check 2M, post 20M, no exit ownership, band 8% to 15%. Bought 10%. At exit 10% × 0.6 = 6%. Required exit 50M ÷ 0.06 = 833,333,333. In band. With multiple 10: 200,000,000.
- Payoff 1B exit, 20% ownership, 20% carry, 5 partners: 200M × 0.2 = 40M; ÷ 5 = 8,000,000.

## Self-check
- Required exit × ownership at exit = fund size.
- Ownership bought × post-money = check.
- Revenue ÷ (customers × share) = yearly revenue per customer; does that look like a real bill?
- Market share times customers should be a number of customers the founder could name a path to.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
