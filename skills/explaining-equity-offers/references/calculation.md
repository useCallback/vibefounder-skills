# Option scenarios: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- Shares offered (at least 1), fully diluted shares (at least 1, not below the offer), strike price (0 or more).
- Vesting months (default 48, at least 1), cliff months (default 12, 0 or more, not above vesting).
- Scenarios, at least one: name, total company equity value at exit, dilution (0 to below 1; 20% = 0.2; default 0), money paid before common (default 0).
- Missing shares, denominator, strike or value: ask. Confirm every default used. Outside the limits: error.

## Steps

1. Ownership now % = 100 x shares / fully diluted, 4 decimals. Full exercise cost = shares x strike, 2 decimals.
2. Per scenario: common = larger of 0 and (equity value - paid before common).
3. Price per share = common x (1 - dilution) / fully diluted. Show 4 decimals; keep full precision.
4. Ownership after dilution % = 100 x shares / fully diluted x (1 - dilution), 4 decimals.
5. Gain per share = larger of 0 and (price - strike). Worth exercising only if price is strictly above strike.
6. For months 12, 24, 36 and 48:
   - vested = 0 if month is below the cliff; else shares x (smaller of month and vesting months) / vesting months, rounded **down**;
   - exercise cost = vested x strike; gain before tax = vested x gain per share. 2 decimals.
If the exit price already includes dilution, use dilution 0. Preferences are simplified: one amount leaves before common holders share.

## Spreadsheet

B1 shares, B2 fully diluted, B3 strike, B4 months, B5 cliff, B6 value, B7 dilution, B8 paid before.
- Price B9 `=MAX(0,B6-B8)*(1-B7)/B2`; gain B10 `=MAX(0,B9-B3)`.
- Vested, month in A13: `=IF(A13<B$5,0,INT(B$1*MIN(A13,B$4)/B$4))`; cost `=ROUND(B13*B$3,2)`; gain `=ROUND(B13*B$10,2)`.

## Worked example

20,000 of 2,000,000 shares, strike 0.50, 48 months, cliff 12. Ownership 1.0%; full exercise cost 10,000.
"Flat": value 10,000,000, dilution 0.2, nothing before common.
- Price 10,000,000 x 0.8 / 2,000,000 = 4.0000. Ownership 0.8%. Gain per share 3.50.

| Month | Vested | Cost | Gain before tax |
|---|---|---|---|
| 12 | 5,000 | 2,500 | 17,500 |
| 24 | 10,000 | 5,000 | 35,000 |
| 36 | 15,000 | 7,500 | 52,500 |
| 48 | 20,000 | 10,000 | 70,000 |

"Low": value 5,000,000, paid before common 5,000,000: common 0, price 0, not worth exercising, gain 0. Cost rows are unchanged; vested shares can be worthless.

## Self-check

- Cost + gain = vested x price whenever it is worth exercising. Vested never falls and never exceeds shares.
- Ownership after dilution = ownership now x (1 - dilution). Price x fully diluted / (1 - dilution) returns common.
- Illustration, not a forecast; before tax.
