# Chance of at least one success: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- p: chance that one test succeeds, strictly between 0 and 1 (5% = 0.05).
- Either n, a whole number of tests of at least 1, or a target chance strictly between 0 and 1.
- Missing p: ask for a range and calculate both ends. Do not invent it. Other values: error.
- Assumes tests are independent and have the same chance.

## Chance with n tests

1. q = 1 - p.
2. Independent % = 100 x (1 - q^n), 1 decimal.
3. Fully linked % = 100 x p, 1 decimal. This is the case when one shared cause makes all fail together.
4. Report **both**. The real chance can fall as low as the linked one.
Compute q^n by squaring: q^2, q^4, q^8 ... and multiply the powers that add up to n. Keep at least 8 decimals.

## Tests needed for a target

1. n = ln(1 - target) / ln(1 - p), rounded up, and at least 1.
2. Check n and n - 1 by the formula above: n must reach the target and n - 1 must not. If n - 1 also reaches it (ignore differences under 0.000000000001), use n - 1 and check again.
3. Report the chance with n tests, both ways.
No logarithms: multiply q by itself until the product is at or below 1 - target; the number of factors is n. Use a spreadsheet above about 30 factors.

## Spreadsheet

- Chance `=ROUND(100*(1-(1-p)^n),1)`
- Tests `=MAX(1,ROUNDUP(ROUND(LN(1-target)/LN(1-p),9),0))`, then check n - 1.

## Worked examples

p = 0.05, n = 10:
- q = 0.95. q^2 = 0.9025; q^4 = 0.81450625; q^8 = 0.66342043.
- q^10 = q^8 x q^2 = 0.59873694. 1 - that = 0.40126306: 40.1%. Linked: 5.0%.
p = 0.05, target 0.9:
- ln(0.1) = -2.302585; ln(0.95) = -0.051293; ratio 44.89; n = 45.
- 0.95^44 = 0.10467: 89.5%, too low. 0.95^45 = 0.09944: 90.1%, enough. Linked: 5.0%.
p = 0.5, target 0.75: ratio exactly 2; 1 - 0.25 = 75.0%. n = 2; linked 50.0%.
p = 0.6, target 0.5: one test is enough (60.0% both ways).

## Self-check

- Independent chance is at least p, below 100% before rounding, and never above 100 x n x p.
- Reverse: (1 - chance)^(1/n) should return q.
- More tests never lower the chance. With n = 1 both results are equal.
