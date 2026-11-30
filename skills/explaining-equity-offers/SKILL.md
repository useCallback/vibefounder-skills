---
name: explaining-equity-offers
description: Produces a plain equity offer sheet with shares, denominator, percent, strike, exercise cost, vesting by year and flat, low and high exit scenarios. Use when a founder says "make an equity worksheet for this offer", "teach an employee what these options mean", "explain 1%" or "close against a big-company salary". Not for deciding grant size (building-compensation-frameworks, evaluating-equity-trades).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Explaining equity offers

Prevents "you get 1%" without a denominator, cost, time or the chance of zero.

## Light path

Give five lines: shares, total fully diluted shares, strike, vesting dates, cost to exercise. Add one case where the value is zero.

## Ask

- Shares, fully diluted total and date, strike, grant type, vesting and exercise window.
- Board and plan approval status.
- Last preferred price and preferences, if the company will disclose them.
- Future dilution assumption and exit cases. The candidate's country only for adviser questions.

## Procedure

1. Confirm numbers against the cap table and plan. Mark anything not approved as "proposed".
2. State shares and percent together, with the date.
3. Explain option: the right to buy at the strike, after vesting, before expiry.
4. Pick cases: zero, flat, 2x, 4x of a stated company value (house rule adds zero).
5. Calculate each case with `references/calculation.md`, including dilution and money paid before common.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. Show years 1 to 4: vested, cost to exercise, gain before tax.
7. Explain leaving: cliff, exercise window, what happens if unexercised, repurchase rights.
8. Add candidate-friendly terms if truly offered: early exercise, long window, secondary sale access.
9. Let the candidate take it away and ask an independent adviser.

## Decision rules

- Give shares and denominator every time (Nathoo).
- Value per share after dilution is compared with the strike. If an exit price per share already includes dilution, set dilution to 0; do not count it twice.
- 1% can become 0.1% and be worth more, or worth nothing. Show both.
- Longer exercise windows help employees; they affect tax type and plan rules, so ask counsel (Altman mentions 10 years).
- **Equity or profit share:** equity suits a company built for a large exit; profit share suits a profitable company that will not sell.
- Do not compare an employee grant with founder shares unless founding is the real alternative.
- Cordova built her own spreadsheet before joining Stripe: make it easy for candidates to rebuild yours.

## Mistakes to check

- Using the preferred share price as if it were the option's value.
- Ignoring liquidation preference, exercise cost and tax.
- Probability-free "potential" numbers in a large font.
- Percent of issued shares, not fully diluted.
- Pressuring a decision with the best case only.

## International founders

Tax may arise at grant, vest, exercise or sale. Some countries need filings or restrict foreign grants. Tell the candidate to get local advice; the company should too.

## Output

1. One-page sheet: numbers, date, status, vesting calendar.
2. Scenario table with zero, flat, 2x, 4x.
3. Plain risks and glossary (strike, cliff, exercise, preference, fully diluted).
4. Questions for a tax adviser.

## Limits

Illustration, not forecast, valuation, tax or securities advice. Not reviewed by a lawyer or CPA. Do not send; the signed grant controls. Stop if share counts cannot be confirmed.

## Sources

- [Startup mechanics (Kirsty Nathoo, YC CFO, 2017 examples)](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics); [Equity for founders (Stripe Atlas with Orrick)](https://stripe.com/guides/atlas/equity); [Employment (Stripe Atlas/Orrick)](https://stripe.com/guides/atlas/employment): grants, vesting, employment
- [23 Tactical Company Building Lessons (Cristina Cordova, ex-Stripe, Notion)](https://review.firstround.com/23-tactical-company-building-lessons-learned-from-scaling-stripe-and-notion/): candidate spreadsheet
- [Team and execution (Sam Altman, YC)](https://www.ycombinator.com/library/dR-how-to-start-a-startup-team-and-execution); [Vinod Khosla on How to Build the Future (Khosla Ventures)](https://www.ycombinator.com/library/6N-vinod-khosla-on-how-to-build-the-future): terms and grant debate
- [What early stage founders should know about comp (Kaitlyn Knopp and others)](https://review.firstround.com/what-early-stage-founders-should-know-about-comp-the-rules-to-break-and-a-few-you-should-actually-follow/): candidate equity guide
