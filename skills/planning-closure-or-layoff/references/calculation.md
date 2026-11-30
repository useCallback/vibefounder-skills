# Closing cash ledger: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs (one currency)

- As-of date, cash, restricted cash (default 0 only if the founder confirms none). Items: name, date, amount (minus = money out).
- An inflow counts only if the founder states it is certain. Otherwise list it as ignored.
- Monthly net burn: optional, above 0. Used only for the last-day estimate.
- Missing as-of or cash, bad date or amount: stop and ask. Item dated before as-of: error; include it in cash, or date an unpaid item as-of. No countable item: error.
- Last-day estimate assumes every listed outflow is a closing cost still due in full after waiting. Leave normal running costs out of items when using it.
- Over about 30 items, use the spreadsheet below.

## Steps

1. Usable cash = cash - restricted cash.
2. Remove uncertain inflows; list their names.
3. Sort by date; on the same day, outflows before inflows.
4. Balance = previous balance + amount, starting from usable cash. Write every row.
5. Closing cash = last balance. Lowest cash = smallest of usable cash and all balances.
6. First shortfall = date of the first balance below 0 (exactly 0 is not a shortfall); else none.
7. Reserve needed = total of all outflows, as a positive number. Certain inflows do not reduce it.
8. If burn is given: spare = usable cash - reserve. Spare below 0: "already passed". Otherwise days = spare x 30 / burn, rounded **down**; last day = as-of + days.
Round money to 2 decimals for display only. Spare of 0 gives the as-of date itself.

## Spreadsheet

A date, B amount, C name, sorted; usable cash in `$F$1`.
- Balance `=$F$1+SUM(B$2:B2)`. Lowest `=MIN($F$1,D2:D200)`. Reserve `=-SUMIF(B2:B200,"<0")`.
- Last day `=IF($F$1-G1<0,"already passed",asof+INT(($F$1-G1)*30/burn))` with the reserve in G1.

## Worked example

As-of 2026-11-30, cash 200,000, burn 60,000. Severance -100,000 on 12-31; wages -50,000 on 12-15; "maybe" +99,999 on 12-01, not certain.
- Ignored: maybe. Usable 200,000. 12-15: 200,000 - 50,000 = 150,000. 12-31: 150,000 - 100,000 = 50,000.
- Closing 50,000; lowest 50,000; no shortfall. Reserve 150,000.
- Spare 50,000; 50,000 x 30 / 60,000 = 25 days; Nov 30 + 25 = 2026-12-25.
Example 2: cash 10, burn 5; on 12-01 out -50 and certain in +100. Out first: -40, then 60. First shortfall 12-01, lowest -40, closing 60. Reserve 50; spare -40: already passed.

## Self-check

Closing = usable cash + all counted inflows - reserve. Going backwards from closing must return usable cash. Lowest is never above usable cash or closing.
Arithmetic only. Legal priority, trust money and filing duties are not modelled.
