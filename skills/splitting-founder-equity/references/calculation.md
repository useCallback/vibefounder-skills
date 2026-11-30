# Vesting and repurchase: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs, per grant

- Holder, shares (whole, at least 1), price paid per share (0 or more, exact decimals), vesting start, leave dates.
- Vesting months (default 48, at least 1), cliff months (default 12, 0 or more, not above vesting). Confirm defaults.
- Dates YYYY-MM-DD. Missing: ask. Leave date before start, or a bad number: error.
- Acceleration, transfers and buyback deadlines are not modelled. The signed agreement controls.

## Steps

1. Adding months: same day number in the target month; if that day does not exist, the last day of that month. Always count from the original start date.
2. Months served n = (leave year - start year) x 12 + leave month - start month. If start + n months is after the leave date, subtract 1.
3. Vested = 0 if n is below the cliff. Otherwise shares x (smaller of n and vesting months) / vesting months, rounded **down** to a whole share.
4. Unvested = shares - vested.
5. Vested % of grant = 100 x vested / shares, 2 decimals.
6. Repurchase cost = unvested x price, exact; do not round.
7. Cliff date = start + cliff months. Fully vested = start + vesting months.
Multiply before dividing. On the cliff date itself the cliff is met.

## Spreadsheet

A shares, B price, C start, D leave, E vesting months, F cliff.
- Months G `=(YEAR(D2)-YEAR(C2))*12+MONTH(D2)-MONTH(C2)-IF(EDATE(C2,(YEAR(D2)-YEAR(C2))*12+MONTH(D2)-MONTH(C2))>D2,1,0)`
- Vested H `=IF(G2<F2,0,QUOTIENT(A2*MIN(G2,E2),E2))`; cost `=(A2-H2)*B2`; cliff date `=EDATE(C2,F2)`. `DATEDIF` can differ at month ends; do not use it.

## Worked example

A: 4,000,000 shares at 0.00001, start 2026-01-15, 48 months, cliff 12. Cliff date 2027-01-15; fully vested 2030-01-15.

| Leave | Months | Vested | Unvested | Vested % | Repurchase |
|---|---|---|---|---|---|
| 2027-01-14 | 12 - 1 = 11 | 0 | 4,000,000 | 0.00 | 40.00000 |
| 2027-01-15 | 12 | 1,000,000 | 3,000,000 | 25.00 | 30.00000 |
| 2027-03-15 | 14 | 1,166,666 | 2,833,334 | 29.17 | 28.33334 |
| 2028-01-15 | 24 | 2,000,000 | 2,000,000 | 50.00 | 20.00000 |
| 2031-01-01 | 60 - 1 = 59 | 4,000,000 | 0 | 100.00 | 0 |

Month 14: 4,000,000 x 14 / 48 = 1,166,666.67, rounded down.
Month end, B: 1,000 shares at 0.01, start 2026-01-31. Leave 2027-02-28: 13 months, because the 13-month anniversary falls on Feb 28. 1,000 x 13 / 48 = 270.83: 270 vested, 730 unvested, 27.00%, cost 7.30. Leave 2027-03-30: 14-month anniversary is Mar 31, so still 13.

## Self-check

Vested + unvested = shares. Repurchase / price = unvested (if price is above 0). Vested x vesting months <= shares x months served. Vested never falls as the leave date moves later. Count the months again on a calendar.
