# Calculation: share of present value after year N

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

- g = growth in year 1 as a decimal (0.6 = 60%). Required; must be above -1.
- r = discount rate as a decimal. Required.
- F = fade: whole years for growth to move in a straight line to terminal growth. Required; 0 or more.
- T = terminal growth. Default 0.03; must be above -1.
- N = "after year". Default 10; whole number, 1 or more.

Stop if r is not above T (value would be infinite) or any bound fails. If g, r or F is missing, ask; do not supply market numbers yourself.

## Steps

1. H = the larger of F and N. This is the last explicit year.
2. Cash flow in year 1 is 1 (the answer is a share, so the unit does not matter).
3. Growth from year t to t+1: if t <= F, G(t) = g + (T - g) x (t - 1) / F; if t > F, G(t) = T. With F = 0 growth is always T, and g has no effect.
4. CF(t+1) = CF(t) x (1 + G(t)). Continue to CF(H+1).
5. PV(t) = CF(t) / (1 + r)^t for t = 1 to H.
6. Tail = CF(H+1) / (r - T) / (1 + r)^H.
7. Late = sum of PV(t) for t above N, plus Tail. Total = sum of all PV(t), plus Tail.
8. Share = Late / Total. Report as a percentage with 1 decimal. Repeat for three sets of guesses and report the range.

Closed form when F = 0: share = ((1 + T) / (1 + r))^N.

## Spreadsheet (use when H is above about 5)

Put g, r, F, T, N in H1:H5. Row 2 is year 1: A2 `1`, B2 `1`, C2 `=B2/(1+$H$2)^A2`.
- A3 `=A2+1`
- B3 `=B2*(1+IF(A2<=$H$3,$H$1+($H$4-$H$1)*(A2-1)/$H$3,$H$4))`
- C3: copy C2 down. Fill to year H+1, but use only years 1 to H in the sums.
- Tail: the CF(H+1) cell, then `/($H$2-$H$4)/(1+$H$2)^MAX($H$3,$H$5)`

## Worked example 1 (g 0.4, r 0.25, F 2, T 0.04, N 2)

| t | CF | G(t) | PV |
|---|---|---|---|
| 1 | 1 | 0.40 + (-0.36)(0)/2 = 0.40 | 1 / 1.25 = 0.8 |
| 2 | 1.4 | 0.40 + (-0.36)(1)/2 = 0.22 | 1.4 / 1.5625 = 0.896 |
| 3 | 1.708 | | |

Tail = 1.708 / 0.21 / 1.5625 = 5.205333. Late = 5.205333 (no explicit year is above 2). Total = 0.8 + 0.896 + 5.205333 = 6.901333. Share = **75.4%**.

## Worked example 2 (g 0.6, r 0.3, F 15, T 0.03, N 10)

Sum of PV years 1-10 = 15.1772. Years 11-15: 1.9240 + 1.8056 + 1.6417 + 1.4447 + 1.2291 = 8.0451. CF(16) = 67.1920; tail = 67.1920 / 0.27 / 1.3^15 = 4.8619. Late = 12.9070; total = 28.0842. Share = **46.0%**.

## Self-check

- Early share (years 1 to N / total) plus late share = 100%.
- Share is between 0 and 100%. A larger N must lower it.
- F = 0: compare with the closed form. Example T 0.1, r 0.2, N 1: 1.1 / 1.2 = 91.7%.
- Say that the answer depends mostly on the guesses.
