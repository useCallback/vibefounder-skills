---
name: judging-product-market-fit
description: Builds an evidence ledger for product-market fit by segment and returns confirmed, weak or absent, with false positives removed and the cheapest disproving test. Use when a founder asks "do we have PMF or am I kidding myself", "we sold five logos at $15K, is that fit", "are users polite or hooked", "what does our NPS mean" or "should we scale now". Includes metrics steps. Not for pre-product calls (grading-demand-signals) or staged benchmarks for sales-led B2B (diagnosing-b2b-fit-level).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Judging product-market fit

Strong founders can sell a weak product for years. Fit is shown by what users do when you stop pushing, one segment at a time.

PMF: product-market fit, when a defined group keeps using and paying for a product that meets a strong need.

## Light path

Ask: what happens if you stop pushing for a month? Ask for one retention curve and the top reason people pay. If the curve does not flatten or reasons differ, say "weak" and name the test.

## Ask

- Exact segment and product. Split if there are several.
- Retention by cohort, renewals, payments, price, discounts.
- Share of growth that is unaided; source of each customer.
- Survey results with counts. No numbers, no verdict.

## Procedure

1. State segment and product; name the value event and how often it naturally happens.
2. Build the ledger, weakest to strongest: words, time, references, money, renewal.
3. **Sale test** (Noon): at least five customers, a sustainable price, the same reason, willing to vouch.
4. **Return:** days 1, 3, 7 and 30 for frequent use, by cohort (Rusenko); otherwise the natural period. The curve must flatten.
5. **Survey:** "how would you feel without it?" 40% very disappointed is Ellis's benchmark; needs enough active users.
6. **Silence test** (Gong): users complain when absent, go quiet when it works, then pay.
7. Compute the metrics with [references/calculation.md](references/calculation.md). Keep counts beside percentages.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
8. Remove founder charisma, warm introductions, discounts, launch spikes, press and one-time shocks.
9. Ask: does work flood in, or must you invent it each week?
10. Verdict per segment and per stage (use, pay, upgrade, enterprise), plus the cheapest disproving test.

**Checkpoint:** which line would change your verdict if it were false? Verify that line first.

## Decision rules

- Few who love beat many who like (Altman). No early unaided growth suggests that the product is not good enough.
- NPS about 50 or more (Rusenko, self-serve); others use 40. Behaviour and renewal outrank both.
- Judge renewals by cohort; blended churn is distorted by growth.
- $15K a year may be too low for enterprise (Noon). LTV:CAC (lifetime value against cost to win a customer) of 3 to 5 is healthy (Palan).
- Ten dollars sold for five gives no signal (Graham).
- Founder mood logged through the day is a trend hint (Palan), never proof.
- Before fit: stay small (under about 20 people in Rusenko's talk) and plan many more iterations than you expect, 20 to 30.

**Disagreements, kept apart: how does it feel?**

| View | Who | Where it fits |
|---|---|---|
| You will know; users arrive unexplained | Altman, Akhund (enterprise excepted) | Self-serve, broad market |
| Never felt it until a few million in ARR | Hsu (Retool) | Horizontal tool |
| Visible only in hindsight | Reshef (Gong) | Sales-led |
| Can be found before building | Glasgow | Known problem |

RevenueCat hesitated despite overload: use overload **and** retention. Altman (2017) would not track total users early; YC office hours push one growth number. Pick one metric tied to the value event.

## Mistakes to check for

- Registrations, press and partnerships as evidence.
- Friends who did not return: that is a verdict, not noise.
- Fit treated as permanent or company-wide. Shippo claims it three times, by segment.
- RevenueCat's remembered survey bar of 75%: wording unclear, do not use.
- Forcing a weak fit for years. Akhund spent two years per idea at Heyzap.

## Examples, not benchmarks

Gong: 11 of 12 design partners paid at once. Mercury: a $1M deposit, unassisted, four days after launch; yet only 2 of about 100 founders liked the early version. Weebly: daily signups fell between press spikes for 18 months; turned around month 20. Consumer curves as one talk showed them: Netflix about 70% at 12 months, Blue Apron still falling to 10% at 24 (dated).

## Output

Ledger: evidence | segment | strength | false-positive check | source. Metrics with counts. Verdict: confirmed, weak, absent, unknown. Missing test with cost and date. Action: search, focus or scale.

## Stop and limits

Not a valuation or investment opinion. Missing retention means "unknown". If weak for long, go to deciding-pivot-or-persist; for cohort detail, diagnosing-retention.

## Sources

- [Material Security's Path to PMF (Ryan Noon, Abhishek Agrawal)](https://review.firstround.com/material-securitys-path-to-product-market-fit/): sale test
- [Gong's Path to PMF (Eilon Reshef, CPO)](https://review.firstround.com/gongs-path-to-product-market-fit/), [Mercury's Path to PMF (Immad Akhund)](https://review.firstround.com/mercurys-path-to-product-market-fit/), [Retool's Path to PMF (David Hsu, CEO)](https://review.firstround.com/retools-path-to-product-market-fit-lessons-for-getting-to-100-happy-customers-faster/), [Productboard's Path to PMF (Hubert Palan, CEO)](https://review.firstround.com/productboards-path-to-product-market-fit/), [Shippo's Path to PMF (Laura Behrens Wu)](https://review.firstround.com/shippos-path-to-product-market-fit/): signals and contrasts
- [8 Product Hurdles Every Founder Must Clear (Ryan Glasgow, Sprig)](https://review.firstround.com/8-product-hurdles-every-founder-must-clear-this-pm-turned-founder-shares-his-playbooks/): 40% survey
- [Making Startups Powerful (Paul Graham)](https://paulgraham.com/powerful.html): subsidy
- [How To Find Product Market Fit (David Rusenko, Weebly)](https://www.youtube.com/watch?v=0LNQxT9LvM0), [How to Get Users and Grow (Gustaf Alstromer)](https://www.youtube.com/watch?v=T9ikpoF2GH0): return, renewals, curves
- [How and Why to Start a Startup (Sam Altman, Dustin Moskovitz)](https://www.ycombinator.com/library/7e-how-and-why-to-start-a-startup), [How to Start a Startup: Introduction (Sam Altman, Dustin Moskovitz)](https://www.ycombinator.com/library/dQ-how-to-start-a-startup-introduction), [How to Succeed with a Startup (Sam Altman)](https://www.ycombinator.com/library/89-how-to-succeed-with-a-startup), [RevenueCat founders](https://www.ycombinator.com/library/d3-revenuecat-powering-subscriptions-for-the-app-economy), [Startup Advice: AI GTM, Pivoting, How to Hire (YC partners)](https://www.ycombinator.com/library/N2-startup-advice-ai-gtm-pivoting-how-to-hire): love, word of mouth, overload, reasons
- [Supabase (Paul Copplestone, CEO)](https://review.firstround.com/how-supabase-became-the-essential-infrastructure-for-the-ai-era-paul-copplestone-co-founder-ceo/): stages of fit
