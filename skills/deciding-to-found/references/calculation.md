# Calculation: founding versus joining

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

All amounts are pre-tax, undiscounted and in one currency.

## Inputs

- Years (above 0). Yearly salary on each side (not given = 0; say so).
- Each side: a list of outcomes, possibly empty. Each outcome: exit value, stake at exit AFTER dilution (0-1), probability p (0-1), preferences (default 0), cost of exercising options (default 0).
- Set preferences to 0 where investors would convert to common. Probability left over pays zero.

Stop if p or stake is outside 0-1, outcome money is negative, a required item is missing, or one side's probabilities add to more than 1.

## Steps, for each side

1. Payout = max(0, max(0, exit - preferences) x stake - cost).
2. Equity EV (expected value) = sum of p x payout. P = sum of p.
3. Salary total = salary x years. EV = equity EV + salary total.

Then compare:

4. Difference = found EV - join EV (whole units).
5. Chance of no listed outcome = 1 - P, each side.
6. Average found payout when an outcome happens: A = found equity EV / found P. If P or A is 0, break-even is "none" and not reachable.
7. Need = (join EV - found salary total) / A. Break-even probability = max(0, need), 4 decimals. Reachable only if need <= 1.
8. Sensitivity grid: a and b each 0.5, 1, 2. Cell = found equity EV x a + found salary total - join equity EV x b - join salary total. Leave out a cell where found P x a or join P x b is above 1.

Round P and EVs to 4 decimals, differences and grid cells to whole units.

## Worked example 1 (5 years)

Found: salary 60,000. Outcome 1: exit 100M, preferences 20M, stake 0.10, p 0.02. Outcome 2: exit 30M, preferences 20M, stake 0.10, p 0.10.
Join: salary 200,000. Exit 20B, stake 0.0005, cost 100,000, p 0.10.

- Found payouts: 80M x 0.10 = 8,000,000; 10M x 0.10 = 1,000,000. Equity EV = 160,000 + 100,000 = 260,000. P = 0.12. Salary 300,000. EV = 560,000.
- Join payout: 10,000,000 - 100,000 = 9,900,000. Equity EV = 990,000. P = 0.10. Salary 1,000,000. EV = 1,990,000.
- Difference = -1,430,000. No listed outcome: found 0.88, join 0.90.
- A = 260,000 / 0.12 = 2,166,667. Need = (1,990,000 - 300,000) / 2,166,667 = 0.78. Break-even **0.78**, reachable.

Grid (found minus join):

| | join x0.5 | join x1 | join x2 |
|---|---|---|---|
| found x0.5 | -1,065,000 | -1,560,000 | -2,550,000 |
| found x1 | -935,000 | -1,430,000 | -2,420,000 |
| found x2 | -675,000 | -1,170,000 | -2,160,000 |

## Worked example 2 (5 years)

Found: salary 0, exit 100M, stake 0.1, p 0.1: payout 10M, EV 1,000,000. Join: salary 100,000, exit 20B, stake 0.0005, p 0.1: 1,000,000 + 500,000 = 1,500,000. Difference -500,000. A = 10M; need = 1,500,000 / 10M = **0.15**.

Edge: exit 10M with preferences 20M pays 0, so break-even is "none".

## Self-check

- Reverse: break-even x A + found salary total must equal join EV when need is 0 or more (0.78 x 2,166,667 + 300,000 = 1,990,000).
- The grid's x1, x1 cell equals the difference.
- For each side, P + chance of no listed outcome = 1.
- No payout exceeds exit x stake.
