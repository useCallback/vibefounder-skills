---
name: tearing-down-pricing-pages
description: Reviews a pricing page line by line and returns rewritten copy, a smaller plan grid, better plan names, removed decisions and a short list of price tests. Use when a founder says "tear down our pricing page", "rename our plans", "is our free plan hurting us", "should enterprise say contact us" or "nobody picks the middle plan". Not for choosing tier structure from usage data (designing-pricing-tiers) or AI charge units (choosing-ai-pricing).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Tearing down pricing pages

Pricing pages list everything the company built instead of helping one buyer choose. Remove decisions, then raise the question of price.

Most rules here come from one Stripe Atlas guide. Its cases are the author's suggestions and results are mostly not reported. Treat as tests.

## Light path

From a screenshot or URL the founder gives: list the five changes with the largest effect, in order, with new words for the headline and plan names. Stop.

## Ask

- The page (text or image), and the traffic it receives.
- Who buys, what they compare with, and what they would otherwise pay a person to do.
- The value axis: what grows when the customer succeeds (jobs, revenue handled, recordings). Not your cost axis.
- Plan mix: customers and money per plan.
- Which plans or add-ons almost nobody buys.
- Trial and refund terms.

## Procedure

1. Say the buyer and comparison in one sentence.
2. Headline: continue the sale. Not "Pricing", not "simple, transparent". Pattern: pays for itself with one [unit of value], only if true.
3. Show at most three plans plus "talk to us". Hide rare ones.
4. Name plans by who the customer is: hobbyist, professional, small store.
5. Remove "unlimited" at low prices. Cap flat plans by company size, then charge per head.
6. Put free and guarantee in small text. Default to yearly with a visible monthly switch, and show the real total for both.
7. Keep only differences that make somebody pay more. Add priority support to a paid plan.
8. Separate audiences onto their own pages: end users, partners, academics.
9. Anchor to the full cost of the employee or expert replaced. Add personal setup to yearly or middle plans.
10. Enterprise: a conversation, not a "choose plan" button with a trial.
11. Read it as a nervous buyer: what happens at the limit, at renewal, when leaving?
12. Schedule a review each quarter.

## Decision rules (Stripe Atlas, low-touch B2B, verify)

- Starting set $49, $99, $249; yearly with one month free. Adjust to value, not to this.
- $199 is seen much like $249. X.99 looks cheap in B2B. $49 against $50 rarely matters.
- Keep the card requirement early; see diagnosing-saas-health for the condition.
- Enterprise starting points in one case: $10k a year, or $25k licence plus $5k a year; a better service agreement as a $10k line. The first ten enterprise calls are for learning.
- Trial calls: about 80% learning, 20% showing.
- Refund generously; disputes are usually lost anyway.
- Selling through advisers such as accountants: services margin near 30% against software resale near 80% in the author's example. Show the adviser that margin on their own page.

**Free plan or not?** Atlas leans to charging. Ron Gabrisko and a16z support free tiers where use spreads inside a company. Condition: product-led expansion against a value tool for one buyer.

**Higher price or lower barrier?** Segment grew after asking much more. Adam Guild's Owner cut the upfront price and moved to a per-order fee for fast uptake. Condition: if fee and the customer's sale happen together, a per-event fee removes fear.

Aaron Epstein (YC): simplicity beats optimisation for young companies.

## Price tests worth running

1. Add a higher plan to see who takes it.
2. Rename plans only.
3. Remove one plan.
4. Yearly default against monthly default, with totals shown.
5. Double the price for new customers in one segment.

Use one at a time, judged on retained money per visitor after 60 days (house rule). For required traffic see reviewing-growth-roadmaps.

## Mistakes to check for

- Priced under incumbents because the product is young.
- A low unlimited plan that enterprise buyers point to.
- Long feature lists.
- Free that signals unreliable to serious buyers.
- Charging more for slower, longer work when the buyer wants speed.
- Fake crossed-out prices, false countdowns, hidden renewal, hard cancellation, pre-selected extras: leave out.

## International

Payroll anchors assume US-like wages; replace with local cost. Show local currency and say if tax is included. Yearly prepayment is unusual in some countries; keep monthly visible.

## Output

1. Verdict in three lines.
2. Before and after copy: headline, plan names, plan lines, buttons, small text.
3. New grid.
4. Removed decisions, each with a reason.
5. Two tests with metric and length.
6. Questions that need customer evidence.

## Stop

Do not publish. Use no invented customer logos, quotes or results. Price display and auto-renewal laws differ; list questions for counsel; not reviewed by a lawyer.

## Sources

- [Pricing low-touch SaaS](https://stripe.com/guides/atlas/saas-pricing), Stripe Atlas: teardown rules and cases (CoinTracker, KitchenWhiz, accountant channel).
- [Business models](https://www.ycombinator.com/library/Gh-yc-guide-to-business-models), Aaron Epstein, YC: simplicity.
- [Owner's path](https://review.firstround.com/owners-path-to-product-market-fit/), Adam Guild: per-order fee.
- [Segment](https://www.ycombinator.com/library/86-how-to-start-a-startup-finding-product-market-fit), Peter Reinhardt: higher price.
- [Databricks CRO](https://www.saastr.com/top-10-learnings-from-databricks-cro-ron-gabrisko-on-scaling-sales-from-under-1m-to-a-200b-company/), Ron Gabrisko; [bottom-up pricing](https://a16z.com/bottom-up-pricing-packaging-let-the-user-journey-be-your-guide/), a16z: free tiers.
