# Calculation: exit trap and personal runway

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

Amounts in one currency, after tax if possible.

## Inputs

Required: savings, monthly take-home (above 0), monthly spend now, monthly spend after leaving.
Optional: monthly flexible income (default 0), vesting list (date, amount), leaving dates. Missing vesting counts as none; say so.

Stop and ask if a required number is missing, an amount is negative, take-home is 0 or less, or a date is not a real date (write YYYY-MM-DD).

## Steps

1. Unvested total U = sum of all listed vesting amounts.
2. Unvested to savings = U / savings (2 decimals). If savings = 0, no ratio.
3. Share of take-home spent = spend now / take-home (2 decimals).
4. Trap sign = yes only if all hold, before rounding: share spent >= 1; ratio >= 2 (or savings = 0); U above 0.
5. Net monthly need = spend after leaving - flexible income.
   - 0 or less: no runway number; write "flexible income covers spending".
   - Otherwise runway in months = savings / net need (1 decimal). This is today's savings; it does not add later saving or vesting.
6. Sort the leaving dates. For each: vested by then = sum of amounts dated on or before it (a vest on the leaving date counts as received); forgone = sum of amounts dated after it (2 decimals).

## Worked example 1

Savings 120,000; take-home 11,000; spend 10,000; after leaving 5,500; flexible income 1,000; vest 45,000 on 2027-02-15; leave 2027-01-31 or 2027-03-01.

- U = 45,000. Ratio = 45,000 / 120,000 = 0.375, shown 0.38.
- Share spent = 10,000 / 11,000 = 0.909, shown 0.91. Below 1: **no trap sign**.
- Net need = 4,500. Runway = 120,000 / 4,500 = 26.67, shown **26.7 months**.

| Leave | Vested by then | Forgone |
|---|---|---|
| 2027-01-31 | 0 | 45,000 |
| 2027-03-01 | 45,000 | 0 |

## Worked example 2

Savings 100,000; take-home 10,000; spend 10,000; after leaving 6,000; flexible 1,000; vests 150,000 on 2027-02-15 and 100,000 on 2027-08-15; leave 2027-01-01 or 2027-02-15.

- U = 250,000; ratio 2.5; share spent 1.0. All three conditions hold: **trap sign yes**.
- Runway = 100,000 / 5,000 = 20.0 months.
- Leave 2027-01-01: vested 0, forgone 250,000. Leave 2027-02-15: vested 150,000, forgone 100,000.
- With spend 7,000 instead, share is 0.7: no trap sign. With flexible income 6,000, net need is 0: no runway number.

## Self-check

- For every date: vested + forgone = U. Later dates never forgo more.
- Reverse: runway x net need = savings, within rounding.
- Ratio x savings = U, within rounding.
- Tax and share-price moves are ignored; say so.
