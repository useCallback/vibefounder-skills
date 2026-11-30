# Squad capacity: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs, per squad per month

- Engineers, ramped engineers, announcements, dates due, dates hit, hires it can absorb, planned hires. Each a number, 0 or more.
- Time split in percent: keep running, debt, new value. All three are needed.
- Missing value: ask. Do not put 0.
- Errors: no squads; ramped above engineers; dates hit above dates due; time split differs from 100 by more than 1.
- Over about 30 squads, use a spreadsheet.

## Steps

1. Output per ramped engineer = announcements / ramped, 2 decimals. Ramped 0: no value.
2. Date-hit % = 100 x hit / due, 1 decimal. Due 0: no value, band "no data".
3. Band, using the rounded percentage:

| Date-hit % | Band |
|---|---|
| 90 or more | expected |
| 85 to below 90 | fine |
| above 80 to below 85 | watch (house rule for the gap) |
| 80 or less | worrying |

4. Report the time split as given.

## Flags

- Dates due below 10: "fewer than 10 dates: weak evidence" (also when 0).
- Debt below 20%: "engineering-led capacity below 20%". Exactly 20 is fine.
- Planned hires above absorb: report planned - absorb "hire(s) more than it can absorb".
The other bands are from Epling, Vanta. Do not average squads together; report each.

## Spreadsheet

A squad, B engineers, C ramped, D announcements, E keep, F debt, G new, H due, I hit, J absorb, K planned.
- Output `=IF(C2=0,"",ROUND(D2/C2,2))`; hit rate in M `=IF(H2=0,"",ROUND(100*I2/H2,1))`.
- Band `=IF(M2="","no data",IF(M2>=90,"expected",IF(M2>=85,"fine",IF(M2>80,"watch","worrying"))))`.
- Input check `=AND(C2<=B2,I2<=H2,ABS(E2+F2+G2-100)<=1)`.

## Worked examples

Core: 8 engineers, 6 ramped, 9 announcements, split 30/20/50, 10 due, 9 hit, absorb 2, planned 3.
- 9 / 6 = 1.50. 100 x 9 / 10 = 90.0: expected. Split 100.
- Dates 10: no weak flag. Debt 20: no flag. 3 - 2 = 1 hire more than it can absorb.
Edge: 5 engineers, 0 ramped, 2 announcements, split 60/10/30, 6 due, 5 hit, absorb 1, planned 1.
- Output: no value. 500 / 6 = 83.33, rounded 83.3: watch.
- Flags: fewer than 10 dates; debt below 20%. Hires equal absorb: no flag.

## Self-check

Output x ramped returns announcements; rate x due / 100 returns hits (within rounding). Rate is 0 to 100. Band edges to test: 90 expected, 89 fine, 85 fine, 84 watch, 80 worrying.
