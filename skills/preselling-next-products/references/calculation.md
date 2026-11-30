# Calculation: presale revenue range

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

- k = signed: customers who committed at the stated price (whole number).
- n = called (whole number, above 0).
- E = eligible: customers like the ones called (whole number, 0 or more).
- P = yearly price, currency per customer (0 or more).

Stop and ask if any is missing, n is 0, k is negative or above n, or E or P is negative.

## Steps

1. 95% Wilson interval. With z = 1.96 and z^2 = 3.8416:
   - p = k / n. Centre = (p + z^2 / (2n)) / (1 + z^2 / n).
   - Half-width = z x sqrt(p(1 - p) / n + z^2 / (4 n^2)) / (1 + z^2 / n).
   - Low = max(0, centre - half-width); high = min(1, centre + half-width).
2. Rates: low, observed p, high, as percentages with 1 decimal.
3. Yearly revenue for each = unrounded rate x E x P, to whole units.

Spreadsheet, k, n, E, P in A2:D2:
- Low rate (E2): `=MAX(0,(A2/B2+3.8416/(2*B2)-1.96*SQRT(A2/B2*(1-A2/B2)/B2+3.8416/(4*B2^2)))/(1+3.8416/B2))`
- High rate (F2): `=MIN(1,(A2/B2+3.8416/(2*B2)+1.96*SQRT(A2/B2*(1-A2/B2)/B2+3.8416/(4*B2^2)))/(1+3.8416/B2))`
- Revenue: `=ROUND(E2*$C2*$D2,0)`, and the same with F2 and A2/B2.

## Worked example 1 (k 12, n 20, E 300, P 1,200)

- p = 0.60. z^2/(2n) = 3.8416 / 40 = 0.09604. z^2/n = 0.19208.
- Centre = 0.69604 / 1.19208 = 0.583887.
- p(1 - p)/n = 0.012; z^2/(4n^2) = 3.8416 / 1600 = 0.002401; sum 0.014401; square root 0.12000417.
- Half-width = 1.96 x 0.12000417 / 1.19208 = 0.197309.
- Low = 0.386578; high = 0.781196.
- E x P = 360,000.

| | Low | Observed | High |
|---|---|---|---|
| Rate | 38.7% | 60.0% | 78.1% |
| Yearly revenue | **139,168** | **216,000** | **281,231** |

With 6-decimal rates your revenue may differ by 1; keep more decimals or use the spreadsheet.

## Worked example 2 (k 17, n 20, E 100, P 10)

p = 0.85; centre = 0.94604 / 1.19208 = 0.793604; root of 0.006375 + 0.002401 = 0.093680; half-width = 0.154028. Rates 64.0%, 85.0%, 94.8%. Revenue 640, 850, 948.

## Self-check

- Low <= observed <= high, all within 0-100%.
- Revenue / (E x P) returns the rate.
- Observed revenue = k / n x E x P, computed in a different order.
- Low and high are equally far from the centre unless one was cut at 0 or 1.
- The same k/n with a larger n must give a narrower range.
- The range covers sampling luck only. It cannot correct for calling the friendliest customers; say so.
