# Loop arithmetic by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Inputs
- steps: each "per unit of the step before", 0 or more. Rates 0 to 1; counts such as invites each may exceed 1.
- seed users: 0 or more. cycles: whole, 0 or more.
- cycle retention: share still active one cycle later, 0 to 1.
- target K: optional. At least one step. A missing step: ask; do not fill in a guess.

## Steps
1. K = product of all steps. Show 3 decimals.
2. K below 1: each user from elsewhere becomes 1 / (1 - K) users in total, if nothing fatigues. K of 1 or more: skip this line.
3. Cycle 0: new = active = ever = seed.
4. Each next cycle, in this order:
   - new = previous new x K
   - active = previous active x retention + new
   - ever = previous ever + new
   Only the newest users invite. Fatigue and saturation are not modelled.
5. Target, one step at a time: needed value = target K / product of the OTHER steps. Factor = needed / current.
   - Another step is zero: "impossible (another step is zero)".
   - Current value is zero: show the needed value without a factor.
   - A needed rate above 1 is arithmetic only: say it cannot be reached by that step alone. Counts may exceed 1.
Round users to whole numbers only when showing; needed values to 3 significant digits.

## Closed forms
- new in cycle n = seed x K^n.
- ever after n cycles = seed x (1 - K^(n+1)) / (1 - K). For K = 1: seed x (n + 1).
- Every step has the same needed factor, target K / K, when no step is zero.

## Spreadsheet
A2 seed, B2 `=A2`, C2 `=A2`; A3 `=A2*K`, B3 `=B2*retention+A3`, C3 `=C2+A3`; fill down. K: `=PRODUCT(range)`. Replace the words with cells.

## Worked example
Steps 0.2 invite, 5 invites each, 0.4 click, 0.5 signup. Seed 1,000, retention 0.8, 3 cycles, target 0.5.
- K = 0.2 x 5 x 0.4 x 0.5 = 0.200. Multiplier 1 / 0.8 = 1.25.

| Cycle | New | Active | Ever |
|---|---|---|---|
| 0 | 1,000 | 1,000 | 1,000 |
| 1 | 200 | 1,000 x 0.8 + 200 = 1,000 | 1,200 |
| 2 | 40 | 800 + 40 = 840 | 1,240 |
| 3 | 8 | 672 + 8 = 680 | 1,248 |

- Target 0.5, each x2.50: invite 0.5; invites each 12.5; click 1; signup 1.25 (a rate above 1: not reachable alone).
Second case: 100 x 0.1 x 0.5 x 0.1 gives K = 0.5. For K = 1 the last step needs 1 / 5 = 0.2.

## Self-check
- Put each needed value back into the product: it must give the target.
- ever after 3 cycles: 1,000 x (1 - 0.2^4) / 0.8 = 1,000 x 0.9984 / 0.8 = 1,248.
- With K below 1, ever never passes seed / (1 - K) = 1,250.
- Active never exceeds ever.
