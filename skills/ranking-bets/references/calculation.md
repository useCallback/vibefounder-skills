# Bet ranking and failure gate: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs (one currency)

- Burn for the **whole** plan period (3 to 6 months), above 0. Cash: optional; without it ruin cannot be checked, so say so.
- Per bet: potential, care, advantage (0 to 10); payoff low and high; probability low and high (0 to 1); cost of a failure (above 0).
- Ranges need 0 <= low <= high. A missing or bad value: stop and ask. Do not supply payoffs.
- If the founder has no payoffs, rank by scores and say value and gate were not computed.
- Over about 30 bets, use a spreadsheet.

## Steps

1. Value range: low = low payoff x low probability; high = high payoff x high probability. 2 decimals.
2. Cost share = cost / burn. Show 100 x share, 1 decimal; test the unrounded share.
3. Upside test: low payoff >= 10 x cost = pass; else high payoff >= 10 x cost = range; else fail. Probability is not used.
4. Ruin: cash given and cost >= cash.
5. Gate: **fail** if share above 20%, or ruin, or upside fail. Otherwise the upside result (pass or range). Exactly 20% is allowed.
6. Flags: "failure costs more than 20% of period burn"; "RUIN: failure uses all cash"; "10x upside only at the high estimate" (range) or "upside below 10x cost" (fail).
7. Sort by potential, highest first; ties by high value. The gate does not change the order.
8. Overlap: for each pair, ranges overlap if A low <= B high and B low <= A high (touching counts). Use the rounded values. Overlapping bets cannot be separated by these numbers.

## Spreadsheet

B potential, E pay low, F pay high, G prob low, H prob high, I cost; burn `$N$1`, cash `$N$2`.
- Values `=E2*G2`, `=F2*H2`. Upside in L `=IF(E2>=10*I2,"pass",IF(F2>=10*I2,"range","fail"))`.
- Gate `=IF(OR(I2/$N$1>0.2,AND($N$2<>"",I2>=$N$2),L2="fail"),"fail",L2)`.

## Worked example

Burn 600,000; cash 2,000,000.

| Bet | Potential | Payoff | Probability | Cost |
|---|---|---|---|---|
| A | 9 | 500,000 to 100,000,000 | 0.02 to 0.1 | 60,000 |
| C | 7 | 1,000,000 to 2,000,000 | 0.1 to 0.2 | 150,000 |
| B | 5 | 600,000 to 900,000 | 0.4 to 0.6 | 50,000 |

- A: value 10,000 to 10,000,000. Share 10.0%. 10 x cost 600,000: low fails, high passes. Gate range.
- C: value 100,000 to 400,000. Share 25.0%: too high. 10 x cost 1,500,000: high only. Gate fail, two flags.
- B: value 240,000 to 540,000. Share 8.3%. 10 x cost 500,000: low passes. Gate pass.
- Order A, C, B. All three pairs overlap (C and B: 100,000 <= 540,000 and 240,000 <= 400,000).

## Self-check

Value / probability returns payoff. Share x burn returns cost. Number of pairs = n(n-1)/2. Change the top two assumptions and redo.
