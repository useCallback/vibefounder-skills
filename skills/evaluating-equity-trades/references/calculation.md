# Equity equation: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- Break-even: equity offered as a fraction strictly between 0 and 1 (7% = 0.07).
- Hire: improvement i above 1 (1.2 = company worth 20% more); company profit, 0 or more (0.5 = 50% margin kept); annual cash cost, 0 or more; overhead, 1 or more, default 1.5 (use 1 if the cost is fully loaded); valuation above 0, same currency.
- Missing: ask. Do not guess improvement or valuation. Outside the limits: error.

## Break-even uplift

Required improvement % = 100 x (1 / (1 - n) - 1), 2 decimals.

## Hire offer

1. Ceiling = (i - 1) / i. Show as % (break-even equity).
2. After company profit = ceiling / (1 + profit).
3. Cash cost share = annual cash cost x overhead / valuation.
4. Offer = after company profit - cash cost share.
5. Offer below 0 (unrounded): cash alone exceeds the estimated benefit at this valuation.
6. Sensitivity: x = 1 + (i - 1) x f for f = 0.5, 0.75, 1, 1.25, 1.5. Offer(x) = ((x - 1)/x) / (1 + profit) - cash cost share.
Keep full precision; show percentages with 2 decimals and x with 3. An exact tie in the last digit may round either way.

## Spreadsheet

B1 i, B2 profit, B3 cost, B4 overhead, B5 valuation.
- Offer % `=ROUND(100*((B1-1)/B1/(1+B2)-B3*B4/B5),2)`. Break-even `=ROUND(100*(1/(1-n)-1),2)`.
- Sensitivity: x in A8 `=1+(B$1-1)*0.5`, then `=ROUND(100*((A8-1)/A8/(1+B$2)-B$3*B$4/B$5),2)`.

## Worked examples

Break-even: 0.07: 1 / 0.93 = 1.0752688: 7.53%. 0.30: 1 / 0.7 = 1.4285714: 42.86%.
Hire: i 1.2, profit 0.5, cost 60,000, overhead 1.5, valuation 2,000,000.
- Ceiling 0.2 / 1.2 = 0.1666667: 16.67%. / 1.5 = 0.1111111: 11.11%.
- Cash 90,000 / 2,000,000 = 0.045: 4.50%. Offer 0.0661111: 6.61%.

| x | (x-1)/x | / 1.5 | Offer % |
|---|---|---|---|
| 1.1 | 0.0909091 | 0.0606061 | 1.56 |
| 1.15 | 0.1304348 | 0.0869565 | 4.20 |
| 1.2 | 0.1666667 | 0.1111111 | 6.61 |
| 1.25 | 0.2000000 | 0.1333333 | 8.83 |
| 1.3 | 0.2307692 | 0.1538462 | 10.88 |

Cash too high: i 1.05, profit 0.5, cost 200,000, overhead 1.5, valuation 2,000,000. 4.76%, 3.17%, cash 15.00%, offer -11.83%: cash alone exceeds the benefit.

## Self-check

- Break-even: (1 - n) x (1 + uplift) = 1. Ceiling: (1 - ceiling) x i = 1.
- (Offer + cash share) x (1 + profit) = ceiling. The middle sensitivity row equals the offer; rows rise with x.
- The result is only as good as i and the valuation. Report a range when rows change the answer.
