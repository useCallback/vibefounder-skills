# Calculation: B2B fit level and efficiency

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

Required: customers (count) and ARR (annual recurring revenue, currency). Optional; leave "not given" if missing:
- Months at level.
- Net burn and net new ARR, same period.
- Quarter revenue, prior quarter revenue, prior quarter sales and marketing (S&M) spend: all three or none.
- Starting ARR, expansion, contraction, churned: one cohort, one year. With a starting ARR, missing movements count as 0; say so.
- Gross margin as a share (0.62).

Stop if customers or ARR is negative, an input is not a number, gross margin is above 1, starting ARR is given as 0 or less, or prior S&M is 0 or less with all three quarter fields given.

## Level

| Level | Customers | ARR |
|---|---|---|
| Below L1 | under 3 | - |
| L1 nascent | 3 to under 5 | under 500,000 |
| L2 developing | 5 to under 25 | 500,000 to under 5,000,000 |
| L3 strong | 25 to under 100 | 5,000,000 to 25,000,000 inclusive |
| L4 extreme | 100 or more | above 25,000,000 |

Read each column. If they differ, use the lower (house rule) and say that the signals disagree.

## Metrics (2 decimals for multiples, 1 for percentages)

1. Burn multiple = net burn / net new ARR. If net new ARR is 0 or less: no meaningful multiple, worse than any threshold.
2. Magic number = (quarter revenue - prior quarter revenue) x 4 / prior quarter S&M.
3. NRR % (net revenue retention) = 100 x (starting ARR + expansion - contraction - churned) / starting ARR.
4. Gross margin % = 100 x gross margin.

## Checks (use the rounded metric; a missing metric is "not given")

| Level | Magic number | NRR % | Gross margin % | Burn multiple |
|---|---|---|---|---|
| L2 | >= 0.5 | >= 100 | >= 50 | <= 5 |
| L3 | no check | > 110 | > 60 | <= 3 |
| L4 | > 1 | > 120 | > 80 | < 1 |

Below L1 and L1 have no checks.

Stuck, only if months are given: L1 range 6-12 months, L2 range 12-18. Below the range "not yet"; inside, both ends included, "inside the stuck range"; above "past the stuck range". Other levels: no reading.

## Worked example 1

12 customers, ARR 900,000, 14 months at level; net burn 600,000; net new ARR 300,000; quarter revenue 225,000, prior 180,000, prior S&M 240,000; starting ARR 600,000, expansion 90,000, contraction 20,000, churned 40,000; margin 0.62.

- Customers 12: L2. ARR 900,000: L2. They agree: **L2 developing**.
- Burn multiple 600,000 / 300,000 = 2.0, meets <= 5.
- Magic number 45,000 x 4 / 240,000 = 0.75, meets >= 0.5.
- NRR 100 x 630,000 / 600,000 = 105.0, meets >= 100.
- Margin 62.0, meets >= 50.
- 14 months: inside the stuck range. (19 months: past it.)

## Worked example 2

4 customers, ARR 2,000,000: customers say L1, ARR says L2. Level **L1 nascent**; signals disagree; no checks. 2 customers, ARR 0: below L1.

## Self-check

- Reverse: burn multiple x net new ARR = net burn; magic number x prior S&M / 4 = revenue change; NRR% x starting ARR / 100 = ending cohort ARR.
- NRR with no expansion cannot exceed 100. Margin cannot exceed 100.
- The thresholds are one investor's: verify before use.
