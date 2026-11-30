# Calculation: fit metrics

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

Use any of the four parts; at least one is needed. A missing part stays "not given". Survey results under 30 answers are a small sample (house rule).

## 1. NPS (net promoter score)

Input: scores 0-10, not empty. Stop if a score is outside 0-10 or not a number.
- Promoters = scores 9 or more; detractors = 6 or less; passives = the rest.
- NPS = 100 x (promoters - detractors) / n, 1 decimal.

Example: 10, 9, 7, 3. Promoters 2, passives 1, detractors 1. NPS = 100 x (2 - 1) / 4 = **25.0**; n = 4, small sample.

## 2. Disappointment survey

Input: counts of very, somewhat, not (all three; whole numbers). Stop on a negative or when all are 0.
- n = very + somewhat + not. Very % = 100 x very / n, 1 decimal.
- Meets 40% when very / n >= 0.40, before rounding.

Example: 9, 8, 5. n = 22; 9 / 22 = 40.9%; **meets 40%**, small sample. Boundary: 4 of 10 meets; 39 of 100 does not.

## 3. Renewals, per cohort

Input: eligible (above 0) and renewed (0 to eligible). Stop otherwise.
- Renewal % = 100 x renewed / eligible, 1 decimal. Keep renewed/eligible beside it. Do not merge cohorts.

Example: 17 of 20 = **85.0%**.

## 4. Retention curve

Input: at least 3 increasing periods, and one active share (0-1) for each. Stop otherwise. Use one unit for all periods; day curves and month curves are not comparable.
- For each neighbouring pair: decline % per period = (share1 - share2) / share1 / (period2 - period1) x 100, 2 decimals. If share1 is 0, use 100. A rise gives a negative decline.
- Flattening = last share above 0 AND the last two declines, after rounding, are each under 2 (house rule).
- Last active % = 100 x last share, 1 decimal.

Example: periods 1, 3, 7, 30; shares 0.50, 0.40, 0.35, 0.34.

| Pair | Drop / first share | Period gap | Decline % |
|---|---|---|---|
| 1 to 3 | 0.10 / 0.50 = 0.2 | 2 | 10.00 |
| 3 to 7 | 0.05 / 0.40 = 0.125 | 4 | 3.13 (3.125) |
| 7 to 30 | 0.01 / 0.35 = 0.028571 | 23 | 0.12 |

The last two are 3.13 and 0.12; 3.13 is not under 2: **not flattening**. Last active 34.0%.
Second example: periods 1-4, shares 0.6, 0.4, 0.398, 0.396: last declines 0.50 and 0.50, so **flattening**.

## Spreadsheet (over about 30 answers)

- NPS, scores in A2:A500: `=100*(COUNTIF(A2:A500,">=9")-COUNTIF(A2:A500,"<=6"))/COUNT(A2:A500)`
- Curve, periods in A and shares in B, in C3: `=IF(B2=0,100,ROUND((B2-B3)/B2/(A3-A2)*100,2))`

## Self-check

- Promoters + passives + detractors = n; promoter % minus detractor % = NPS; NPS is within -100 to 100.
- The three survey percentages add to 100% (allow 0.1 for rounding). Reverse: % x n = count.
- Rebuild each share: share1 x (1 - decline / 100 x period gap) = share2, within rounding.
