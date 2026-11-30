# Uplift with a 95% interval by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Up to about 10 accounts per group by hand; more: the spreadsheet (Google Sheets or Excel).

## Inputs
- contacted and control: each a list of accounts with start and end (spend or usage at the start and end of the same period).
- Include every contacted account, also those that never replied. Churned accounts have end 0.
- start above 0 (growth from zero is undefined: stop and say which accounts); end 0 or more.
- At least 2 accounts per group. randomized: yes only if a random draw chose the groups.

## Steps
1. Growth per account = end / start - 1.
2. Per group: mean, and variance = sum of (growth - mean)^2 / (number - 1), `=VAR.S`.
3. Uplift = contacted mean - control mean.
4. pa = contacted variance / na; pb = control variance / nb. Both zero: the interval is the uplift itself; go to 8.
5. df = (pa + pb)^2 / (pa^2 / (na - 1) + pb^2 / (nb - 1)). Keep the fraction.
6. t = two-sided 95% Student value for df. Exact: x `=BETA.INV(0.05,df/2,0.5)`, then t `=SQRT(df*(1/x-1))`, df as a cell.
   Do not use T.INV.2T with a fractional df: it drops the fraction.
   By hand, between table rows: use the t of the next LOWER df (wider, safer) and say "approximate". Above 120: 1.980.
7. Interval = uplift minus and plus t x sqrt(pa + pb).
8. Verdict: low end above 0: "contacted accounts grew more". High end below 0: "contacted accounts grew less". Otherwise "no clear difference".
9. Warnings: not random: "accounts were not randomly assigned: this is a comparison, not proof of cause". Fewer than 20 in either group (house rule): "treat the interval as rough".
Show 4 decimals.

t table (df: t). 1: 12.706; 2: 4.303; 3: 3.182; 4: 2.776; 5: 2.571; 6: 2.447; 7: 2.365; 8: 2.306; 9: 2.262; 10: 2.228; 12: 2.179; 15: 2.131; 20: 2.086; 25: 2.060; 30: 2.042; 40: 2.021; 60: 2.000; 120: 1.980.

## Spreadsheet
Contacted growth in C2:C500, control in F2:F500. Mean `=AVERAGE(C2:C500)`, pa `=VAR.S(C2:C500)/COUNT(C2:C500)`, the same for control, then the steps above.

## Worked example
Contacted 100 to 120 and 100 to 140. Control 100 to 100 and 100 to 120. Random: not stated.
- Growth 0.2, 0.4: mean 0.3, variance (0.01 + 0.01) / 1 = 0.02. Control 0, 0.2: mean 0.1, variance 0.02.
- Uplift 0.2. pa = pb = 0.01; pa + pb = 0.02; sqrt = 0.141421.
- df = 0.0004 / (0.0001 + 0.0001) = 2. t = 4.3027. Width 0.6085.
- Interval -0.4085 to 0.8085: no clear difference. Both warnings.

## Self-check
- The middle of the interval is the uplift.
- df lies between the smaller of na - 1 and nb - 1, and na + nb - 2.
- An end of the interval close to 0: call it borderline and recompute in a spreadsheet before paying on it.
- Recompute one account's growth from each group from the raw numbers.
