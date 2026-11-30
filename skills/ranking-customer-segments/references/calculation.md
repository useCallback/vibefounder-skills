# Calculation: segment ranking

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

- Segments: name, customer count, and a value for each metric (blank = unknown).
- Metrics: each marked "high" or "low", whichever is better.
- Minimum customers M (default 5).

Stop and ask if there are no metrics, a direction is not high or low, a name or customer count is missing, or fewer than two segments have M or more customers. Over about 30 segments use a spreadsheet.

## Steps

1. Set aside segments with fewer than M customers: "too small to rank".
2. For each metric, if any remaining segment has no value, leave that metric out for all and report it. Stop if no metric is left.
3. Rank each metric: best = 1. Ties share the average of the places they cover (two tied for 1st and 2nd each get 1.5).
4. Rank sum = sum of a segment's ranks. Lower is hotter. List lowest first; equal sums in alphabetical order.
5. Top = every segment with the lowest sum (there may be several, listed alphabetically).
6. Sensitivity, only if two or more metrics are left: remove one metric at a time, re-add the other ranks, and write the top each time.
7. Top is stable only if step 6 was possible and every removal gives exactly the same top list. With a single metric it is not stable.

Spreadsheet rank with averaged ties, values in B2:B20: best is high `=RANK.AVG(B2,$B$2:$B$20,0)`; best is low `=RANK.AVG(B2,$B$2:$B$20,1)`.

## Worked example 1 (M = 5)

| Segment | Customers | CAC (low) | Retention (high) |
|---|---|---|---|
| A | 9 | 1 | 0.9 |
| B | 9 | 2 | 0.9 |
| C | 9 | 3 | 0.1 |
| D | 2 | 0 | 1 |

(CAC = cost to win one customer.) D has 2 customers: too small to rank.

| Segment | CAC rank | Retention rank | Sum |
|---|---|---|---|
| A | 1 | 1.5 | **2.5** |
| B | 2 | 1.5 | 3.5 |
| C | 3 | 3 | 6.0 |

Top: A. Without CAC: A 1.5, B 1.5, C 3, so top is A and B. Without retention: top is A. "A, B" differs from "A": **not stable**.

## Worked example 2

Metrics x and y, both high. Segment A: 5 customers, x = 1, y blank. Segment B: 5 customers, x = 2, y = 1. Metric y is left out. Ranks on x: B 1, A 2. Top: B. One metric left, so no sensitivity and not stable.

## Self-check

- For S ranked segments, each metric's ranks add to S x (S + 1) / 2 (here 3 x 4 / 2 = 6: 1 + 2 + 3 and 1.5 + 1.5 + 3).
- All rank sums add to that number x metrics used (2.5 + 3.5 + 6 = 12).
- Re-rank each metric from worst to best: place from the worst + place from the best = S + 1.
- Ranked + too small = all segments.
