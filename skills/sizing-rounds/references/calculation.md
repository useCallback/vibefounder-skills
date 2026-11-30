# Raise amount by hand

## Inputs
- `cost_per_headcount_month` (above zero; founders plus hires). Required when there are tiers.
- `raise_buffer_months` (missing means 6).
- Each tier: milestones with `headcount_months` and `other_cost` (missing means 0); `ending_net_burn` per month, `cash_available`, `expected_collections` (missing means 0). Count collections only if contracted.
- `pre_money` per tier (optional, above zero). `step_up` (1 to 10; missing means 5/3, from Graham's example that a 30M post-money needs at least 50M pre-money next).
- Optional upper bound: `hires`, `cost_per_month`, `months`, `special_costs` (missing means 0).
Nothing given: nothing to calculate. Missing pre-money: leave dilution blank; do not guess a valuation. Negative numbers are errors.

## Steps, for each tier
1. Milestone cost = headcount_months × cost_per_headcount_month + other_cost. Round each to 2 decimals.
2. Work = sum of milestone costs.
3. Buffer = ending_net_burn × raise_buffer_months.
4. Raise needed = work + buffer − cash_available − expected_collections, never below 0.
5. Only if pre_money is given and the need is above 0:
   - Post-money = pre_money + need.
   - Dilution % = need ÷ post-money × 100.
   - Next pre-money at least = post-money × step_up.

**Upper bound** (Graham's ceiling) = hires × cost_per_month × months + special_costs.

## Rounding
Money 2 decimals; dilution 2 decimals; next pre-money whole. Multiply by 5 then divide by 3; do not use 1.67.

## Worked example 1
9,000 per headcount-month, buffer 6. Tier: 24 headcount-months, 20,000 other, ending burn 40,000, cash 50,000, no collections, pre-money 4,000,000.
- Milestone 24 × 9,000 + 20,000 = 236,000. Buffer 6 × 40,000 = 240,000.
- Need 236,000 + 240,000 − 50,000 = 426,000.
- Post-money 4,426,000. Dilution 426,000 ÷ 4,426,000 = 0.0962494 = 9.62%.
- Next pre-money at least 4,426,000 × 5 ÷ 3 = 7,376,667.

## Worked example 2
Pre-money 20,000,000, need 10,000,000, no buffer: post-money 30,000,000; next pre-money at least 50,000,000.

## Worked example 3: upper bound
20 hires × 15,000 × 18 months = 5,400,000.

## Table to give the founder
Zero, small and full tier: milestone cost, buffer, cash and collections, raise needed, dilution, post-money, next pre-money.

## Self-check
- Need + cash available + collections = work + buffer (unless the need was cut to 0).
- Dilution % × post-money = need.
- Months covered: need ÷ ending net burn. Does it exceed the plan length plus buffer by a lot? Look for double counting.
- A larger tier must not need less money than a smaller one without a reason.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
