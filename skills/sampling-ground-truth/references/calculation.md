# Defect rates by category: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- One row per category: category, orders, defects. Whole numbers; orders at least 1; defects from 0 to orders.
- At least two different categories. A repeated category, missing value or fraction: stop and ask for a corrected count. Do not estimate.
- Over about 30 categories, or when counting from raw cases, use the spreadsheet.

## Steps

1. N = all orders, K = all defects. Overall % = 100 x K / N, 2 decimals.
2. Per category (n orders, k defects): rate = k / n, shown as %, 2 decimals.
3. Others = (K - k) / (N - n), shown as %, 2 decimals. The category is left out of its own comparison.
4. Relative change % = 100 x (rate / others - 1), 1 decimal, from unrounded rates. Others = 0: no value.
5. 95% Wilson interval with z = 1.96 and p = k / n:
   - d = 1 + z^2 / n (z^2 = 3.8416)
   - mid = p + z^2 / (2n)
   - half = z x square root of ( p(1 - p)/n + z^2/(4n^2) )
   - low = (mid - half) / d, not below 0; high = (mid + half) / d, not above 1. As %, 1 decimal.
6. Thin: n below 30 **or** k below 5 (house rule). Say the evidence is thin.
7. Sort by the displayed rate, highest first.

## Spreadsheet

A category, B orders, C defects, rows 2 to 50; totals ignore blanks.
- Rate `=ROUND(100*C2/B2,2)`
- Others in E (unrounded) `=(SUM(C$2:C$50)-C2)/(SUM(B$2:B$50)-B2)`
- Relative `=IF(E2=0,"",ROUND(100*(C2/B2/E2-1),1))`
- Low `=ROUND(100*MAX(0,(C2/B2+1.96^2/(2*B2)-1.96*SQRT(C2/B2*(1-C2/B2)/B2+1.96^2/(4*B2^2)))/(1+1.96^2/B2)),1)`
- High `=ROUND(100*MIN(1,(C2/B2+1.96^2/(2*B2)+1.96*SQRT(C2/B2*(1-C2/B2)/B2+1.96^2/(4*B2^2)))/(1+1.96^2/B2)),1)`
- Thin `=OR(B2<30,C2<5)`. Raw cases: count with `COUNTIFS`.

## Worked example

multi 200 orders, 27 defects; single 800 orders, 80 defects. N = 1000, K = 107: overall 10.70%.
- multi: 27/200 = 13.50%. Others 80/800 = 10.00%. 0.135/0.10 - 1 = +35.0%.
  d = 1.019208; mid = 0.135 + 0.009604 = 0.144604; inside root 0.000583875 + 0.0000240100 = 0.000607885; root 0.0246553; half 0.0483244. Interval 0.0962796/1.019208 to 0.1929284/1.019208 = 9.4% to 18.9%. Not thin.
- single: 80/800 = 10.00%; others 13.50%; -25.9%; interval 8.1% to 12.3%. Not thin.
Check value: 5 of 10 gives 23.7% to 76.3%.

## Self-check

- Sum of (rate x orders) = K. The rate lies inside its interval. Overall lies between the lowest and highest rate.
- Intervals that overlap widely do not show a difference; the comparison also does not show a cause.
