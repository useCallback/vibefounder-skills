---
name: choosing-ai-pricing
description: Chooses what an AI product charges for (seats, usage, workflow, outcome), sets guardrails, runs a margin stress test on real usage, and plans a paid pilot that can become recurring revenue. Use when a founder asks "seats, credits, usage or outcomes for our agent", "will heavy users put us under water", "how do we price inference" or "design an AI pilot that converts". Not for customers' agents avoiding fees (agent-proofing-prices) or services with human labour (modeling-unit-costs).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Choosing AI pricing

In AI, one heavy user can cost more than the plan earns, and a seat fee can block the use that creates value. Choose the metric first, then test margin with real usage.

## Light path

Founder only fears heavy users: run the stress test below with last month's usage, give the number of losing customers and the worst one, and propose one cap with an alert. Stop.

## Ask

1. What outcome does the buyer name: hours, errors, risk, revenue?
2. Does the product act alone or assist? Can a result be credited to it?
3. Units used per customer last month, and cash cost per unit (no credits).
4. Buyer's need for a predictable bill.
5. Billing today, and how hard it is to change.

## Procedure

1. Interview for outcomes. Define the value metric (what they gain).
2. Place the product on autonomy and attribution.
3. Choose the charge metric from the table.
4. Choose base fee plus scaling fee for stage and forecast needs.
5. Run the stress test in `references/calculation.md` on plan and usage. Prefer a real usage list. If there is none, give a median and a 95th percentile and say it is a guess.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. Run cost multipliers for higher model prices, longer inputs and a more expensive model. Look at losing customers and the worst one.
7. Add guards: cap with early alert, invoice threshold, rate limit. Re-run.
8. Paid pilot with a named champion and a return model built together. Choose the story by buyer: revenue leader, growth; finance, cost; chief executive, what waiting costs.
9. Roll out to new customers first. Back-test on old usage (designing-pricing-tiers).
10. Review on a date. Tune often in small steps; change the model rarely.

## Metric by autonomy and attribution (Pinol and Flint, NFX)

| | Result hard to credit | Result easy to credit |
|---|---|---|
| Assists a person | seats | hybrid |
| Acts alone | usage | outcome |

Charge-metric trade: consumption has certain cost recovery and weak value link; completed workflow sits between; successful outcome has the strongest value link and the most cost risk. NFX quotes only about 5% of firms qualify for outcome pricing today (verify).

## Symptoms and fixes (Stripe)

- Customers repeatedly confused: simplify.
- Revenue does not follow use: change the metric.
- Margin squeezed: limits or reprice.
- Segments behave differently: separate plans.
- Bills swing widely (for example $100k to $300k): commitments.

## Disagreements

- **Pure usage or hybrid?** Clay removed platform fees and grew; Bessemer prefers predictability at scale. Condition: stage, and how much the buyer needs to forecast.
- **Pass model cost through or absorb it?** Vercel and PostHog at cost; Fin absorbs. Condition: your appetite for cost risk and whether use varies by customer.
- **Change often or never?** Databricks' revenue chief says leaving seats later is very hard; Stripe says firms change often (Lovable about ten updates in a year). Condition: the level is easy to change, the metric is not.
- **Forecasts:** Databricks removed a $1,000 per-user fee and consumption rose. One case.

## Rules

- A pilot's budget is not recurring revenue. Write start, end, success number and the price after.
- Free pilots and technical-only validation teach little about willingness to pay.
- Seat fees must not stop wider use.
- Define "outcome" so both sides can check it from logs: what counts, what is reversed, over what window.
- Do not build billing that cannot change. Retell's 16 people were overwhelmed by home-made invoicing (vendor story).

## Mistakes to check for

- Average user simulated; the tail was not.
- Free credits hiding real cost.
- Unlimited at a low price.
- Cap with no warning: the customer stops mid-task.
- Pricing treated as a moat.
- Scaling before variable cost is counted. A reseller, Chipp, had one $29 customer use $4,000 of tokens in a month (vendor story).

## International

Model cost is in dollars; local revenue may not be. Add an exchange case to the multipliers. Tax on usage-based services differs; list questions (see the us-legal pack for US sales tax on usage).

## Output

1. Value metric, charge metric and why, with the rejected alternative.
2. Plan: base, included, overage, cap, alert levels.
3. Stress table by cost multiplier: margin, losing customers, worst.
4. Pilot term sheet draft: champion, success number, price after, dates.
5. Review date and the symptom that triggers change.

## Stop

Without usage or cost data, give the measurement plan and a labelled guess. Pilot terms are drafts; not reviewed by a lawyer or CPA. Survey figures (56% hybrid, 38% pure usage, 92% changed model) come from vendors.

## Sources

- [Pricing AI products](https://stripe.com/guides/pricing-ai-products-lessons-from-leading-ai-companies), Stripe: steps, symptoms.
- [Pricing the AI workforce](https://nfx.com/post/ai-pricing-innovation), Anna Pinol, Pete Flint, Madhavan Ramanujam: matrix, pilots.
- [AI billing infrastructure](https://stripe.com/guides/ai-billing-infrastructure), Stripe (self-promotional): Chipp, Retell, Clay.
- [Databricks CRO](https://www.saastr.com/top-10-learnings-from-databricks-cro-ron-gabrisko-on-scaling-sales-from-under-1m-to-a-200b-company/), Ron Gabrisko: unit choice.
