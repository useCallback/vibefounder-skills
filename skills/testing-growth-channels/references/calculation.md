# CAC and payback by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Inputs, per channel or segment
- spend: everything spent, including wages, 0 or more.
- customers: new paying customers from it, 0 or more.
- net receipts: cash per ACQUIRED customer in month 1, 2, ... after variable cost, refunds and people who left. Not empty.
- buy per month: optional, customers you would buy every month.
Missing receipts: ask for them. Do not project months that were not observed.

## Steps
1. customers = 0: "spent, no customers yet. CAC is undefined, not zero." Stop for this channel.
2. CAC = spend / customers, 2 decimals.
3. Running total of receipts: month 1, months 1-2, ...
4. Net by month = running total - CAC. Month 1's value is the hole, with sign, 2 decimals.
5. Payback month = first month with running total at or above CAC. None if it never happens.
6. Observed value = total receipts. Ratio = observed value / CAC (none when CAC is 0).
7. Band (Cheung, 2014): month 3 or earlier safe; months 4-12 risky; after 12 unsafe; none: "not paid back within the N months observed".
8. With buy per month n, cash over the receipt months, starting at 0. Each month m:
   - pay n x CAC at the start and note the cash; then add n x (running total for month m), because every earlier group also pays.
   - note the cash again. Lowest = smallest of all notes and 0. End = cash after the last month. Whole units.

## Spreadsheet
Receipts in B2:B13, CAC in E1, n in E2. Use only rows with observed receipts.
- C2 running total `=SUM(B$2:B2)`, net `=C2-$E$1`.
- G2 paid back `=C2>=E$1-0.000000001`; payback month = the first TRUE.
- D2 after paying `=-E$2*E$1`, F2 after receiving `=D2+E$2*C2`; D3 `=F2-E$2*E$1`, F3 `=D3+E$2*C3`; lowest `=MIN(0,D2:D13,F2:F13)`.

## Worked example
Search: spend 2,000, customers 10, receipts 100, 50, 50, buy 10 a month.
- CAC 200.00. Running total 100, 150, 200. Net -100, -50, 0. Payback month 3: safe.
- Observed value 200 over 3 months. Ratio 1.0. Hole after month 1: -100 per customer.
- Month 1: pay 2,000, -2,000; receive 1,000, -1,000. Month 2: -3,000; receive 1,500, -1,500. Month 3: -3,500; receive 2,000, -1,500.
- Lowest -3,500. After 3 months -1,500. For n = 1: -350 and -150.
Second: spend 10, one customer, receipts 1: CAC 10, payback none.

## Self-check
- CAC x customers = spend.
- End cash = n x (sum of all running totals) - n x CAC x months: 10 x 450 - 10 x 200 x 3 = -1,500.
- The payback month's running total reaches CAC; the month before does not.
- Receipts per ACQUIRED customer: total receipts in a month / all customers acquired, not only those who stayed.
