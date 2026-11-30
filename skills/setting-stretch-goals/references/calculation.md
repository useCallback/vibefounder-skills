# Goal arithmetic: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- Profit: target value and multiple. Customers: target revenue and price, same period and currency. Growth: now, target, years. All above 0.
- Scores: each result as a fraction of its goal (0.7 = 70%; 0 or more; above 1 allowed). At least one.
- Missing: ask. Never assume a multiple or price. Zero or negative: error.

## Steps

1. Annual profit needed = value / multiple, 2 decimals.
2. Customers needed = revenue / price, rounded **up** (ignore an excess under 0.000000001).
3. Growth: f = target / now (2 decimals shown; keep full precision).
   - Yearly % = 100 x (f^(1/years) - 1), 1 decimal.
   - Monthly % = 100 x (f^(1/(12 x years)) - 1), 2 decimals. Compounded; do not divide yearly by 12.
4. Scores: average = sum / count, 2 decimals. Hit fully = number at 1 or more. Note, first rule that fits, using the unrounded average:
   - every result 1 or more: "every goal hit: no stretch"
   - 0.6 to 0.8 inclusive: "near the 0.7 stretch average"
   - above 0.8: "above the stretch average: are goals safe?"
   - below 0.6: "below the stretch average: warning"

## Roots without a program

- Spreadsheet: `=ROUND(100*((target/now)^(1/years)-1),1)` and `=ROUND(100*((target/now)^(1/(12*years))-1),2)`.
- By logs: f^(1/y) = e^(ln f / y).
- By trial: guess x, raise it to the power, and compare with f. Halve the range until the answer is stable at the shown decimals (usually 10 to 15 rounds). Prefer the spreadsheet for monthly growth.
- Other formulas: profit `=ROUND(V/M,2)`; customers `=ROUNDUP(ROUND(R/P,9),0)`; score `=AVERAGE(A1:A10)`.

## Worked examples

- Profit: 100,000,000,000 / 20 = 5,000,000,000 a year.
- Customers: 100,000,000 / 12,000 = 8,333.33, so 8,334.
- Growth 1,000,000 to 100,000,000 in 5 years: f = 100. ln 100 = 4.605170.
  Yearly: 4.605170 / 5 = 0.921034; e^ = 2.511886: 151.2%. Monthly: / 60 = 0.0767528; e^ = 1.079775: 7.98%.
- Growth 1 to 8 in 3 years: cube root of 8 = 2: 100.0% yearly, 5.95% monthly.
- Scores 0.7, 1, 0.4: 2.1 / 3 = 0.70; 1 hit fully; near the 0.7 stretch average.
- Scores 1, 1: average 1.00; every goal hit: no stretch.

## Self-check

- Profit x multiple = value. Customers x price >= revenue, and (customers - 1) x price < revenue.
- Now x (1 + yearly)^years returns the target; (1 + monthly)^12 returns 1 + yearly. Small differences come from rounding.
- Average lies between the lowest and highest result.
- State which input is a measured fact and which is an assumption.
