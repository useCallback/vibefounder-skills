# Acquihire math by hand

## Inputs
- `price_per_person` (zero or more), `accepted` (whole people; drop decimals). Required.
- `maximum_price` (blank means no limit), `minimum_accepted` (missing means 0).
- `debts`: each name and amount, zero or more. `wind_down` cost (missing means 0).
- `deferred_fraction` of the price paid later (0 to 1; missing means 0).
- `holders`: shares of each, above zero. If any preferred stock has a preference, divide with the steps in `explaining-term-sheets` instead of step 7.
- `retention_pool` and `retention_years` (above zero). Retention is separate from the price.
Missing required number: ask. A debt that is "unknown" is an open question, not zero.

## Steps
1. Condition met = accepted ≥ minimum_accepted. If not met, still show the numbers and say the condition fails.
2. Price = price_per_person × accepted, not above maximum_price.
3. Deferred = price × deferred_fraction. Cash at closing = price − deferred.
4. Claims = all debts + wind_down. Paid in full before shareholders.
5. Left = cash at closing − claims.
6. Shortfall on claims = −left if left is negative, else 0. Left for shareholders = left, not below 0.
7. Each holder = left for shareholders × own shares ÷ all shares.
8. Retention per year = retention_pool ÷ retention_years. Total cost to buyer = price + retention_pool. (Skip if there is no pool.)

## Rounding
Money to 2 decimals at the end.

## Worked example 1
200,000 per person, 8 accept, maximum 2,000,000, minimum 6, note 100,000, wind-down 50,000, 10% deferred, founders 8,000,000 shares, investors 2,000,000, retention 1,000,000 over 4 years.
- 8 ≥ 6: met. Price 1,600,000 (under the maximum). Deferred 160,000. Closing cash 1,440,000.
- Claims 150,000. Left 1,290,000. Shortfall 0.
- Founders 1,290,000 × 0.8 = 1,032,000. Investors 258,000.
- Retention 250,000 a year. Total cost 2,600,000.

## Worked example 2: limits (nothing deferred)
- 12 accept: 2,400,000 is limited to 2,000,000; left 1,850,000.
- 7 accept with minimum 8: price 1,400,000; left 1,250,000; condition **not met**.
- 0 accept: price 0; shortfall 150,000; shareholders 0.

## Table to give the founder
Run low, base and high acceptance: accepted, condition, price, closing cash, claims, shortfall, left, each holder.

## Self-check
- Closing cash + deferred = price.
- Claims paid + left for shareholders = closing cash (when there is no shortfall).
- Holder amounts add up to left for shareholders.
- Retention per year × years = pool.
- Deferred money is not counted for shareholders at closing; say when it may come.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
