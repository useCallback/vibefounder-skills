# Exit payout (waterfall) by hand

## Inputs
- **Exit values** (zero or more), after debt, deal fees, carve-outs and note repayment. If the founder has only a headline price, ask for those deductions.
- **Common holders:** shares of each, above zero. At least one. Exercised options count here.
- **Each preferred class:** shares (above zero), invested, `multiple` (0 to 20; missing means 1), participating yes/no (missing means no), `cap_multiple` (blank means no cap), seniority number (missing means 1; **higher number is paid first**, equal numbers share pro rata).
- Preference = invested × multiple. Cap in money = cap_multiple × invested; a cap below the preference is an error. All names must differ.

Limit: by hand use at most 4 preferred classes. With more (or over ~10 exits) use a spreadsheet and ask counsel to check.

## Payout for one exit and one list of converting classes
1. **Preferences.** Take the classes that do not convert, highest seniority first. If the money left covers the group's preferences, pay all; otherwise each gets preference × (money left ÷ group's total preferences) and nothing remains.
2. **Who shares the rest:** all common, converting preferred, and non-converting *participating* preferred, by shares. Non-converting non-participating gets nothing more.
3. Amount per share = money left ÷ shares taking part.
4. **Cap:** a capped participating class can receive at most cap − preference received in step 1. If step 3 gives it more, give it exactly that room, remove it, and divide what remains among the others by shares. If several hit a cap, remove the one that reaches its limit at the lowest amount per share first. Repeat until nobody is over (at most one round per capped class).
5. Total for each = step 1 + steps 3 and 4.

## Who converts
A class converts only if that pays it strictly more, given what the others do. (Participating without a cap never gains by converting.)

**Shortcut, all classes non-participating:**
a. For each class, preference per share = preference ÷ shares. Sort from lowest.
b. Take the next class. Trial: amount per share = (exit − preferences of all classes still not converting, excluding this one) ÷ (common + already converting + this class's shares).
c. If the trial is more than its preference per share, it converts; go to b. Otherwise stop: this class and all later ones keep preferences.

**Otherwise (any participating class):** list every possible set of converting classes, largest set first (within a size, in the order the classes are listed), and calculate each payout. Accept the first set where every converting class gets more than if it alone stayed, and every other class gets at least as much as if it alone converted. If none passes, say no stable choice was found; do not pick one.

## Rounding
Payouts to 2 decimals at the end only.

## Worked example 1: one class, 1x non-participating
Founders 7,000,000, employees 1,000,000; A has 2,000,000 shares, invested 5,000,000. Preference per share 2.50.
- Exit 3,000,000: trial 3M ÷ 10M = 0.30 < 2.50. A gets 3,000,000; others 0.
- Exit 10,000,000: trial 1.00. A 5,000,000; left 5,000,000 ÷ 8M = 0.625: founders 4,375,000, employees 625,000.
- Exit 25,000,000: trial 2.50, not more than 2.50. A 5,000,000; left 20M ÷ 8M = 2.50: founders 17,500,000, employees 2,500,000.
- Exit 50,000,000: trial 5.00 > 2.50. A converts: 10,000,000; founders 35,000,000, employees 5,000,000.

## Worked example 2: two classes, equal rank
Common F 8,000,000; A 1,000,000 shares, invested 4M (4.00 a share); B 1,000,000 shares, invested 6M (6.00 a share).
- Exit 8M: A trial (8 − 6) ÷ 9M = 0.22 < 4. Claims 10M; A 4 × 0.8 = 3,200,000, B 4,800,000, F 0.
- Exit 45M: A trial (45 − 6) ÷ 9M = 4.3333 > 4: converts. B trial 45 ÷ 10M = 4.50 < 6: stays. A 4,333,333.33; B 6,000,000; F 34,666,666.67.
- Exit 70M: A trial 64 ÷ 9M = 7.11 converts; B trial 7.00 > 6 converts. A 7M, B 7M, F 56M.

## Worked example 3: 1x participating, 2x cap
F 8,000,000; A 2,000,000 shares, invested 5M, cap 10M (room after preference 5M).
- Exit 10M: not converting 5M + 5M × 20% = 6M; converting 2M. Stays: A 6M, F 4M.
- Exit 40M: not converting 5M + 35M × 20% = 12M, limited to 10M; converting 8M. Stays: A 10M, F 30M.
- Exit 60M: not converting limited to 10M; converting 12M. Converts: A 12M, F 48M.

## Self-check
- Payouts add up to the exit (within 0.01). If not, an input or step is wrong.
- No non-converting class gets more than its preference (non-participating) or cap (capped).
- Switch each class once and confirm it does not gain.
- A single class with preference p and shares s converts above p × all shares ÷ s (example 1: 5M × 10M ÷ 2M = 25M).
Not modeled: dividends, option strike prices, escrow, earnouts, taxes, side agreements.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
