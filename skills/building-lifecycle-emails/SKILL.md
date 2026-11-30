---
name: building-lifecycle-emails
description: Designs triggered emails and notifications with segments, suppression rules, drafts, deliverability checks and a test plan. Use when a founder says "design emails for our shop", "fix our abandoned-cart sequence without training people to wait for discounts", "which notifications should users get", "our emails go to spam" or "write a win-back flow". Not for cold outreach to strangers (sales pack) or failed-card messages (recovering-failed-payments).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Building lifecycle emails

Common failure: overlapping sequences, a discount in every message, and a sending address nobody receives. Build the triggers and the stop rules together.

## Light path

One flow, such as abandoned cart: three messages (reminder the same day, offer of help, a true customer story), each with a stop condition, no discount. Draft and stop.

## Ask

- What users buy or do, how often, and the first moment of value.
- Events available now: signup, cart, order, shipment, refund, last use.
- Consent: how each address was collected, which countries.
- Sending tool, domain, hard-bounce and complaint rates.
- Margin per order, and whether discounts are used today.

## Procedure

1. Define tags: prospect, customer, repeat, high value, and product group.
2. Define triggers: welcome, order, shipping, review request after use, abandoned cart, refund, win-back. Skip any without a clear reader benefit.
3. Make sequences mutually exclusive. Write a priority order, for example refund before order before cart before newsletter.
4. Remove promotions the moment a person buys, asks for a refund or opens a complaint.
5. Cart flow: same-day reminder; then a helpful question; then a real testimonial with permission. A discount only for new customers, or after a test shows it adds margin.
6. Notifications: send first-value news to low-engagement people. Facebook's first-like notice raised clicks among people who rarely used it (Alex Schultz). Heavy users need fewer.
7. Set sender rules: retry a hard bounce once or twice, then stop; remove long-inactive addresses; keep marketing apart from receipts and password mail.
8. Draft each message: one purpose, one action, plain subject, sender name, unsubscribe.
9. Test one factor at a time: subject, delay, discount. Keep a group that receives nothing.
10. Judge on margin per recipient and unsubscribes or opt-outs, not opens.

## Decision rules

- Deliverability first. Nothing else matters if mail is not received (Schultz, Stripe Atlas).
- A personal, event-based message beats the same newsletter to all.
- Segment by attitude to price: big spenders get bundles, deal seekers get sales, people in need get reassurance (Atlas).
- Reframe cost honestly: $599.95 over 208 uses is $2.88 each. Only use a real usage figure.
- Break-even for a discount: extra orders must exceed ordinary orders × discount value ÷ (margin − discount value), all per order. If margin is $30 and the discount is $10, you need 50% more orders to keep the same total margin.
- Dated figures from Atlas, verify: about 70% of carts abandoned; lists decay about 22.5% a year.

**Is email worth it?** Schultz called newsletters poor and email dead for people under 25 (2014). Atlas makes it central to e-commerce. Condition: audience, relevance and a trigger. Ask which channel your buyers open.

## Suppression table (fill one row per sequence)

| Sequence | Starts | Stops | Blocked by | Max per week |
|---|---|---|---|---|
| Welcome | first consent | first order | refund open | 2 |
| Cart | cart idle 2 h | order | any order in 7 days | 2 |
| Review | 14 days after delivery | reply | complaint | 1 |

Values are house-rule starting points; change them to the product's rhythm.

## Mistakes to check for

- Discounts that teach people to wait.
- Urgent wording without a true deadline; misleading subjects; hidden unsubscribe: leave out.
- Repeated notifications that make people switch them off for good.
- Shared sending addresses with a poor reputation.
- A review request before the product was used.
- Sequence still running after purchase.
- Bought lists.

## International

Consent rules differ: EU and UK (GDPR and e-privacy), Canada, the US and others. Record the source, date and country of consent. Prepare a question list for local counsel; send in the reader's language and time zone.

## Output

1. Tag and trigger map.
2. Suppression table with priority order.
3. Drafts: subject, body, action, stop condition.
4. Deliverability checklist with current values.
5. Test plan: control group, metric, sample, date.

## Stop

Draft only; send nothing and upload no lists. If consent is unclear, stop and settle it. Not reviewed by a lawyer.

## Sources

- [E-commerce email](https://stripe.com/guides/atlas/email-marketing-ecommerce), Stripe Atlas: flows, segments, dated figures.
- [Growth](https://www.ycombinator.com/library/dU-how-to-start-a-startup-growth), Alex Schultz 2014: deliverability, notifications, view of newsletters.
- Break-even formula, table values and consent log are house rules.
