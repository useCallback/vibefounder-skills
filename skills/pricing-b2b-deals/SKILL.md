---
name: pricing-b2b-deals
description: Builds a value worksheet, price band, cost floor, opening quote, ask script and price-test log for business customers, from the first ten to enterprise. Use when a founder asks "what should I charge my first customers", "what do I quote this enterprise", "am I underpriced", "they pushed back, hold or drop", "ROI sheet for my champion" or "per seat or per company". Not for plan grids (designing-pricing-tiers) or AI usage models (choosing-ai-pricing).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Pricing B2B deals

Founders price from cost or fear and then learn nothing from a quick yes. This prices from the buyer's value, checks the floor, and learns from each answer.

## Light path

A call in an hour: ask what the problem costs per year; take 10% to 20% if this is an early customer; pick the number that feels slightly uncomfortable; use the script below; write down the reaction. Stop.

## Ask

Buyer and champion (the person inside who pushes for you); current alternative and its cost; time, cost, revenue and risk effects with the buyer's numbers; your variable cost at cash prices; how they buy similar tools and what one person can sign; reason you need this customer (learning, logo, cash).

Never fill in value the buyer did not confirm. Mark every guess.

## Procedure

1. With the buyer list: money made, money or time saved, speed, risk avoided. Ask them to attack each assumption.
2. Choose the comparison: what they pay now (replacement), or the people it frees (new). Fully loaded staff cost is about 140% of salary in Stripe Atlas's US-style example.
3. Put low, base, high into the value band in `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Pick a billing unit the customer can forecast.
5. Check the floor. Below it, raise the price, cut cost or decline.
6. Mirror how they buy. Keep it simple; cap usage.
7. Quote in conversation, after showing the product. Very large custom work: learn scope first.
8. Log price, outcome and reaction. Trade terms, not list price.
9. Give the champion a one-page price and return sheet. The debate happens without you.
10. Raise for the next pitch by the rule you chose. Every 8 or more closed pitches, summarise the quote log with `references/calculation.md`.

## Script (adapt, keep true)

- "What does this cost you today, in hours or money?" "Who keeps the workaround alive?" "Is there budget, and where would it come from?"
- "We charge $X a year. Does that fit what you expected?" Then stay silent.
- Pushback: "Is it the amount, the timing or the proof?" Offer smaller scope, yearly payment, a reference or an opt-out, in exchange for something.

## Which share of value?

| Situation | Share | Who |
|---|---|---|
| First customers, shared value sheet | 10-20% | Felicia Curcuru (Binti charged 10%) |
| Obvious value, then raise 5% steps until about 20% lost | 10% start | Kevin Hale, YC (10-5-20) |
| Value proved, some competition | 25-50%, default about a third | Tom Blomfield, YC |

Blomfield's example: 100 agents at $100k loaded is $10M; saving 20% is $2M; quote about $700k.

## How fast to raise?

- About 50% per new pitch until over 25% of deals are lost on price alone (Blomfield).
- Double after each close: Tyler Bosmeny, for early direct deals.
- Year-two step-up inside a two-year deal: Jen Abel, when the sponsor has a fixed budget.
- Reactions near 20% outrageous, 20% cheap, 60% hesitate but accept: Steli Efti.
- Condition: the first two need a steady flow of new pitches; step-up suits few large deals. Choose one.

## Other branches

- **High ask or undercut?** Segment asked $120,000 a year against $120, closed about $18,000. WorkOS undercut a rival. Condition (house rule): undercut only a known rival whose price stops you learning; ask high for a distinct costly problem.
- **Say the price early?** Abel: ballpark only if pushed, talk after a demo, one to one. Airtable and others show price early so buyers know how you earn. Condition: custom enterprise against repeatable product.
- **Enterprise start.** Abel's two episodes give $50-100k and later $100k minimum; about $100k for a 90-day cycle, $250-300k for nine months. Her examples, dated.
- **Large unclear first deal.** Rob Snyder offers ranges and watches the reaction. Use only real figures.
- **Pilot.** 2-4 weeks with the value sheet as the test, or a yearly contract with a 30-60 day opt-out. Pilot budget is not recurring revenue.
- **Usage.** Watch one or two months, then offer a 12-month commitment a little under average use.
- **Commitment?** YC wants committed revenue. Databricks' Ron Gabrisko used no upfront commitment. Condition: fixed-value app against a consumption platform that expands.
- **Publish?** Self-serve yes, value-variable enterprise no. Low price and little competition suit published no-discount.

Discount only for a first user, a named logo, commitment or a later step-up. Show it from list. Enterprise needs such as single sign-on, audit logs, security report and data location can carry a much higher price, up to 10x (Blomfield).

## Mistakes to check for

- Consumer reflex ($19-49). Long free trials. Cost-plus.
- Naming the discount first; different prices for peers who talk.
- An instant yes is read as success; it usually means too low. Best sign: complains, then pays.
- Perfecting price for ten customers. An 80% model is enough (Michael Grinich, WorkOS).
- Lost deals blamed on price without asking.
- Pretending to be bigger. Invented competing buyers. Leave out.

## International

Staff cost, tax on the invoice and payment terms are local. Rebuild the loaded-cost figure per country. Close sells in English and dollars with about 40% foreign customers (verify).

## Output

Value sheet with sources; price band, floor, chosen quote and unit; script; champion one-pager; pilot terms; log template; rule for the next price.

## Stop

Draft only. If the buyer gives no value numbers, quote for learning and say so. Contract and tax wording: not reviewed by a lawyer or CPA. Selling steps are in the sales pack.

## Sources

- [Price for B2B](https://www.ycombinator.com/library/LI-how-to-price-for-b2b), Tom Blomfield. [Business models](https://www.ycombinator.com/library/Gh-yc-guide-to-business-models), Aaron Epstein. [Pricing 101](https://www.youtube.com/watch?v=jwXlo9gy_k4), Kevin Hale.
- [Binti](https://review.firstround.com/bintis-path-to-product-market-fit---8212--lessons-in-immersive-user-research/), [WorkOS](https://review.firstround.com/workos-path-to-product-market-fit/), [Airtable](https://review.firstround.com/airtables-path-to-product-market-fit-lessons-for-building-horizontal-products/): first prices. [Segment](https://www.ycombinator.com/library/86-how-to-start-a-startup-finding-product-market-fit), Peter Reinhardt.
- [Founder-led sales](https://www.youtube.com/watch?v=969dwgu98qc) and [enterprise sales](https://www.youtube.com/watch?v=YS9In813jJ0), Jen Abel. [How to sell](https://www.youtube.com/watch?v=xZi4kTJG-LE), Tyler Bosmeny. [AMA](https://stripe.com/guides/atlas/ama-steli-efti), Steli Efti. [Finding fit](https://www.youtube.com/watch?v=19qrLchbQEc), Rob Snyder.
- [Low-touch SaaS](https://stripe.com/guides/atlas/saas-pricing), Stripe Atlas. [Fintech pricing](https://a16z.com/the-b2b-fintech-pricing-journey/), Andrusko and Amble. [Databricks CRO](https://www.saastr.com/top-10-learnings-from-databricks-cro-ron-gabrisko-on-scaling-sales-from-under-1m-to-a-200b-company/), Ron Gabrisko.
