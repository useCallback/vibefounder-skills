---
name: recovering-failed-payments
description: Splits churn into chosen and failed-payment losses and builds a retry, card-update and message plan with a recovered-revenue measure. Use when a founder says "customers churn because cards fail", "write our dunning emails", "set a retry schedule", "cut involuntary churn" or "how much could we recover". Not for voluntary churn diagnosis (diagnosing-saas-health, diagnosing-retention) or collecting overdue business invoices.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Recovering failed payments

A failed card is often read as a rejected product. The customer still wants it; the payment did not arrive. Fix the mechanics before redesigning anything.

## Light path

Founder has a month of failures: group by reason, compute recovered ÷ recoverable, and draft three messages. Stop.

## Ask

- Last three months: invoices attempted, failed, reason code, later paid, amount, country, method.
- Current retry schedule and messages.
- Is automatic card update on? Are annual plans or other methods offered?
- What access a customer keeps while unpaid.
- Cost per unpaid account, for products with usage cost.

## Procedure

1. Split lost customers: chose to leave, or payment failed and they stopped. Use the invoice record, not a survey.
2. Classify each failure:
   - expired or replaced card;
   - not enough money;
   - bank said no, or wants approval;
   - stolen, closed or suspected fraud;
   - technical.
3. Set a response per class (table below).
4. Turn on automatic card updates where available.
5. Set retries, with a maximum number and a last day. Follow card-network and provider limits (verify).
6. Write messages that start before the failure for expiring cards.
7. Offer another local method, or terms, where the method is the problem.
8. Decide access: grace period, limited use, pause. State it in the message.
9. Offer an annual plan to steady customers, without pressure.
10. Measure monthly by class and country. Change one thing at a time with a control group.

## Response table (house rule, built on the sources)

| Class | Retry | Message | Never |
|---|---|---|---|
| Expired or replaced | after update | link to update, before expiry | daily retry |
| Not enough money | spaced, near local paydays if known | offer later date or smaller plan | shame |
| Bank approval | after customer approves | clear one-tap step | silent retry |
| Fraud or closed | no | ask for a new method | retry |
| Technical | soon, few | only if it repeats | blame customer |

## Decision rules

- Recovery rate = recovered invoices ÷ recoverable failed invoices. Leave fraud and closed accounts out of the bottom number, and say so. Report money recovered minus fees and unpaid usage cost.
- Keep hardship apart from fraud. Hardship deserves terms; fraud does not deserve retries.
- The Stripe guide's example retries every seven days. A schedule to test, not a rule.
- Vendor figures, verify: failed payments up to 25% of churn; about 9% of subscription invoices fail first time; in one media analysis total churn 34% = 24 chosen + 10 failed; involuntary churn 6% on annual and 12% on monthly plans.
- Churn under $10 was 44% against 24% for $100-999 in the same data. Customer mix may explain it; do not raise prices on this alone.
- **Discounts and free trials to save customers?** The Stripe downturn guide suggests them. Early B2B advice prefers paid pilots. Condition: use only for an established subscription with proven retention.

## Message drafts: required parts

1. What failed, for which account and amount.
2. One action and a link the customer reaches from inside the product. Many people distrust payment links by email.
3. What happens to access, and on which date.
4. How to reach a person, and how to cancel. Cancelling must stay easy.

## Mistakes to check for

- Retrying too often, which can raise fraud flags.
- Cutting access on the first failure.
- Counting customers who would have renewed on the first retry as saved by the emails. Use a control group.
- Offering a local method that the provider does not support for renewals.
- Two systems both retrying.
- Keeping paused accounts in MRR.

## International

Banks in some regions ask for approval at renewal. Direct debit is preferred in some countries: Noom found this in Germany. Show local currency. Paydays, holidays and consumer rules differ by country.

## Output

1. Split of losses: chosen and failed, with counts.
2. Failure table by class, country and method.
3. Retry and message plan with limits and access rules.
4. Drafts.
5. Measurement: baseline, control, recovered money, date.

## Stop

Draft only; do not charge, retry or email anyone. Collections, consumer-credit and data rules need local counsel; not reviewed by a lawyer.

## Sources

- [SaaS in a downturn](https://stripe.com/guides/how-saas-businesses-grow-economic-downturn): segmentation, seven-day example, Postmates and Noom cases.
- [Local pricing](https://stripe.com/guides/how-local-pricing-affects-subscription-conversion-for-media-entertainment-and-gaming): churn split, plan and price differences.
- [Payment methods](https://stripe.com/guides/payment-methods): first-attempt failures.
- All Stripe (vendor). Related cases, such as VEED recovering $1.8M in a year, are customer marketing.
