---
name: building-revenue-models
description: Turns how a company makes money into a revenue equation or driver tree, with inputs, owners, a month-by-month forecast, plateau estimate and a ranking of which lever matters most. Use when a founder says "turn this into a formula", "forecast our MRR", "which lever should I improve", "when do we plateau at this churn", "break the revenue target into drivers" or "sales is green but finance is red". Not for runway (modeling-runway) or pricing a deal.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Building revenue models

A forecast made of guesses hides the plateau until growth stops. This builds a small equation whose inputs can be checked every month.

## Light path

One channel, one price: plateau customers = new customers per month ÷ monthly churn. Churn 5% and 10 new a month stops at 200 customers. Give the plateau, today's count and the lever most easily changed. Stop.

## Ask

1. How do leads arrive, per channel?
2. How do leads become customers, step by step?
3. How do customers pay?
4. How do they keep paying, pay more, or leave?
5. For each number: current value, where it is visible monthly, who owns it.

Unknown numbers stay blank. An input nobody can see each month becomes a tracking task before modelling goes on.

## Procedure

1. Write each channel in its own mechanics: active partners × leads per partner; traffic × visit-to-lead rate; ad budget ÷ cost per click × click-to-lead rate.
2. Write conversion as a chain, with separate chains for self-serve and sales-led.
3. Revenue = (last month's customers − lost + new) × average price. Split by tier or annual plan only after the simple version is tracked.
4. Fill the input table. Mark each input measured or guessed.
5. Calculate with `references/calculation.md`. Delay a slow channel with its lag in months.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. Read: path, plateau, month at 90% of plateau, and the effect of a 10% change in each lever.
7. Run low and high cases for every guessed input. If the top lever changes, the guess is the first thing to measure.
8. Choose one lever and one experiment.
9. Next month, put actual beside forecast and correct the inputs, not the story.

## Larger team: driver tree

1. Start at total revenue. Split new, existing, expansion.
2. Split new by segment and geography into leads, opportunity rate, win rate, deal size and cycle time.
3. Agree one definition per node across finance, product and sales before the year starts. Definitions are not debated in reviews.
4. Give each node one owner who controls it. If it needs several skills, split it.
5. When off track, use the tree to find why.

Jeanne DeWitt Grosser (Vercel) likes about a hundred nodes; Adam D'Angelo (Quora) urges startups to focus. Scale with headcount: many inputs may exist, but run only 4 or 5 as KPIs.

## Decision rules

- Levers multiply: +10% acquisition and +10% conversion is +21% (Stripe Atlas).
- Lifetime in months = 1 ÷ monthly churn. At 5% that is 20 months; at $30 a month, $600 of revenue, not profit.
- 95% monthly retention keeps 54 of 100 customers after a year; 90% keeps 28 (YC).
- Price is usually the cheapest lever to change (Atlas, YC). Check it against deciding-when-to-charge and auditing-pricing-performance.
- The most sensitive lever differs: Vercel's sales-led model moved most with deal size, its self-serve model with signup conversion (example).
- The forecast holds leads constant. If leads grow only because someone spends more hours, say so.

## Mistakes to check for

- Setup fees counted as recurring.
- Annual and monthly churn blended without a label.
- Bookings, usage and recognised revenue mixed.
- Partner revenue shown gross when you keep a share.
- Sales green while churn sinks revenue.
- Forcing false numbers on brand or product marketing.
- Lifetime formulas applied to three months of data.
- 1 ÷ churn when churn falls with age: it misstates lifetime. Use cohorts (diagnosing-retention).

## International

Segment by country and currency. A lead in one country may convert at a very different rate; do not average them.

## Output

1. One-page equation in words and symbols.
2. Input table: value, source, owner, measured or guessed.
3. Forecast table for low, base, high.
4. Plateau and month at 90%.
5. Lever ranking and one experiment.
6. What is not modelled.

## Stop

This is a planning model, not accounting. For investor or tax use, have an accountant check it; not reviewed by a CPA. Do not present guessed inputs as traction.

## Sources

- [Revenue formulas](https://www.techstars.com/blog/founder-advice/a-beginners-guide-to-revenue-formulas) and [the perfect formula](https://www.techstars.com/blog/founder-advice/how-to-build-the-perfect-revenue-formula), Steven Plappert (Forecastr, vendor): components and equations.
- [SaaS business](https://stripe.com/guides/atlas/business-of-saas), Stripe Atlas: multiplication, lifetime, plateau.
- [Business models](https://www.ycombinator.com/library/Gh-yc-guide-to-business-models), Aaron Epstein, YC: retention decay.
- [Executive function](https://review.firstround.com/executive-function-jeanne-dewitt-grosser-coo-vercel/), Jeanne DeWitt Grosser: driver tree, sensitivity.
- [What's working](https://www.ycombinator.com/library/8B-how-to-start-a-startup-how-to-get-ideas-and-find-what-s-working), Adam D'Angelo: focus.
