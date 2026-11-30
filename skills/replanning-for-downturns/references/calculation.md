# Downturn targets by hand

Every block is optional; use those with complete inputs. With none, there is nothing to calculate.

## Inputs
- `net_burn_period`, `net_new_arr_period`: same past period; either may be negative. `period_months` above zero.
- `growth_rate` (yearly, −1 or more) and `profit_margin` (may be negative).
- `last_valuation`, `new_multiple` (both above zero). The multiple is a guess after any growth premium: run several.
- `current_arr` (above zero), `cash` (zero or more), `runway_to_keep_months` (missing means 12).
Missing number in a block you need: ask.

## Steps
**Burn**
1. Monthly net burn = net_burn_period ÷ period_months.
2. Burn multiple = net_burn_period ÷ net_new_arr_period, only if net new ARR is above 0. Otherwise write "net new ARR is zero or negative; the ratio has no meaning".

**Rule of 40**
3. (growth_rate + profit_margin) × 100, as percent.

**Catch-up**
4. Target ARR = last_valuation ÷ new_multiple. Gap = target − current ARR, never below 0.
5. Only if monthly burn is above 0 and cash is known: months available = cash ÷ monthly burn − runway_to_keep_months. It can be negative.
6. If target > current ARR and months available > 0:
   - Required monthly growth = (target ÷ current ARR)^(1 ÷ months available) − 1.
   - Required burn multiple at current burn = monthly burn × months available ÷ (target − current ARR).
7. If target > current ARR and months available ≤ 0: write "runway is already at or below the reserve; cut or fund before using this target".
8. If target ≤ current ARR: no growth figure is needed.

## Root without a calculator
Spreadsheet: `=(target/arr)^(1/months)-1`. Or: growth = e^(ln(target ÷ arr) ÷ months) − 1. Check by multiplying (1 + growth) by itself for that many months.

## Rounding
Monthly burn 2 decimals; burn multiples 2; Rule of 40 and months 1; growth 4; ARR whole. Use unrounded months in step 6.

## Worked example 1
Valuation 200,000,000, multiple 10, ARR 10,000,000, cash 24,000,000, burn 12,000,000 and new ARR 4,000,000 over 12 months, growth 50%, margin −30%.
- Monthly burn 1,000,000. Burn multiple 12M ÷ 4M = 3.00. Rule of 40: 50 − 30 = 20.0.
- Target 200M ÷ 10 = 20,000,000. Gap 10,000,000.
- Months 24 − 12 = 12.0. Growth 2^(1/12) − 1 = 1.059463 − 1 = 0.0595 (5.95% a month).
- Required burn multiple 1,000,000 × 12 ÷ 10,000,000 = 1.20, against 3.00 today.

## Worked example 2 (a16z)
Valuation 2,000,000,000 at 15: target 133,333,333. Burn 40M for 10M of new ARR: multiple 4.00.

## Self-check
- Target × multiple = last valuation.
- Current ARR × (1 + growth)^months ≈ target.
- Required burn multiple × gap = monthly burn × months available.
- A higher multiple must give a lower target and lower required growth.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
