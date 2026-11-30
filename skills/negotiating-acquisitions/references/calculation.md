# Founder payout by hand

## Inputs
- `price_scenarios`: one or more named multipliers on the buyer's stock (0.5 = half of signing value). Zero or more. Ask the founder for low, base and high.
- For each founder, their own amounts after preferences, escrow and carve-outs (work those out in `explaining-term-sheets`): `cash`, `free_stock`, `revested_stock`, `top_up_stock` at signing value. Missing means 0; say so. No negatives.
- `stay_probability_by_year`: chance of still being employed at the end of year 1, 2, 3 and so on. Each 0 to 1, at least one, and never rising from one year to the next. These are the founder's guesses; ask, do not invent them.

Re-vested and top-up stock are assumed to vest in equal yearly parts over the years listed.

## Steps, for each founder
1. Stay = average of the yearly probabilities.
2. Locked = revested_stock + top_up_stock.
3. Headline = cash + free_stock + locked.
4. Share that depends on staying = locked ÷ headline (blank if headline is 0).
5. For each price multiplier m:
   - Leaves before first vest = cash + free_stock × m.
   - Probability-weighted = cash + (free_stock + locked × stay) × m.
   - Stays to the end = cash + (free_stock + locked) × m.
Cash is never multiplied by m.

## Rounding
Money 2 decimals; share 4 decimals. Keep stay unrounded.

## Worked example
Cash 2,000,000, free stock 1,000,000, re-vested 3,000,000, top-up 1,000,000. Stay 1.0, 0.8, 0.6. Multipliers 0.5, 1.0, 1.3.
- Stay = 2.4 ÷ 3 = 0.8. Locked 4,000,000. Headline 7,000,000. Depends on staying 4 ÷ 7 = 0.5714.
- Free + locked × stay = 1,000,000 + 3,200,000 = 4,200,000.

| | m = 0.5 | m = 1.0 | m = 1.3 |
|---|---|---|---|
| Leaves before first vest | 2,500,000 | 3,000,000 | 3,300,000 |
| Probability-weighted | 4,100,000 | 6,200,000 | 7,460,000 |
| Stays to the end | 4,500,000 | 7,000,000 | 8,500,000 |

## Errors
Empty scenarios, a negative multiplier, a probability outside 0 to 1, or a probability that rises over time: stop and ask for a correction.

## Self-check
- In every column: leaves ≤ weighted ≤ stays.
- At m = 1, stays to the end = headline.
- Weighted − leaves = locked × stay × m. Stays − leaves = locked × m.
- All founders' headlines together must not exceed the deal price.
Not modeled: tax, lock-up discount, acceleration, earnouts. Results are before tax.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
