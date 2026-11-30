# Funnel math by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".

## Part 1: how many to send (plan)
Inputs: goal (customers, above 0); stage rates from first to last, each above 0 and at most 1. Own rates first; otherwise write "placeholder".
1. Start from the goal at the last stage.
2. Going backwards: need = need / rate. Keep the unrounded number for the next division.
3. Show each stage rounded UP (exact whole numbers stay).

Worked example: goal 3, rates 0.5, 0.1, 0.25, 0.1.
- Demos 3 / 0.1 = 30. Replies 30 / 0.25 = 120. Opens 120 / 0.1 = 1,200. Sends 1,200 / 0.5 = 2,400.
- Result 2,400, 1,200, 120, 30, 3. For goal 1: 800, 400, 40, 10, 1.
Self-check: 2,400 x 0.5 x 0.1 x 0.25 x 0.1 = 3. One-line version: goal / product of rates.
Spreadsheet, rates in B2:B5, goal in B1: `=ROUNDUP(B1/PRODUCT(B2:B5)-0.000000001,0)`.

## Part 2: is it broken or too little data (judge)
Inputs: counts per stage, starting with messages sent; at least two, 0 or more, never rising. Otherwise stop and ask.
For each pair (trials n, successes s):
1. Observed rate = s / n. n = 0: "no data", upper bound 100%.
2. One-sided 95% upper bound: the true rate p at which the chance of s or fewer successes is exactly 5%.
   - s = 0: 1 - 0.05^(1/n). Quick check: about 3 / n.
   - s = n: 100%.
   - Other: spreadsheet `=BETA.INV(0.95,s+1,n-s)` with numbers for s and n. This is exact.
   - No spreadsheet, small s: guess low = s/n and high = 1; take the middle p; chance = sum for k = 0 to s of C(n,k) x p^k x (1-p)^(n-k).
     Chance above 0.05: low = p; otherwise high = p. Repeat until high - low is below 0.0005 (11 rounds). Use high.
   - Quick and usually a little high, only when s is at most a fifth of n: 4.74/n for s=1, 6.30/n for s=2, 7.75/n for s=3, 9.15/n for s=4, 10.51/n for s=5, never above 100%. Write "approximate".
   - Larger s needs the spreadsheet. Without one, give no bound; do not estimate it.
3. Show 1 decimal. The rate you need is still below the bound: "too little data", not "broken".

Worked example: counts 100, 40, 2, 0, 0.
- 40/100 = 40.0%, bound `=BETA.INV(0.95,41,60)` = 48.7%.
- 2/40 = 5.0%, bound `=BETA.INV(0.95,3,38)` = 14.9% (quick: 6.30/40 = 15.8%).
- 0/2 = 0.0%, bound 1 - 0.05^(1/2) = 1 - 0.2236 = 77.6%.
- 0/0: no data, 100%.
- 0 of 100: 1 - 0.05^0.01 = 2.95%. Zero in 100 is not failure when you need 2%.

Self-check:
- The bound is above the observed rate (unless that is 100%) and falls as n grows at the same rate.
- Put the bound back: 2/40 at p = 0.14915: 0.85085^40 + 40 x 0.14915 x 0.85085^39 + 780 x 0.14915^2 x 0.85085^38 = about 0.05.
- Opens and replies use different denominators: check which one before comparing.
