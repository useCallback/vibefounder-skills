---
name: choosing-payment-methods
description: Builds a country by business-model matrix of payment methods with risks, operations and an A/B plan, plus gateway questions and a processor migration runbook. Use when a founder asks "which methods for subscriptions in Brazil, Germany and Malaysia", "ACH, card or transfer for B2B invoices", "do we need stablecoins", "which payment gateway" or "move to a new processor without breaking cards". Not for checkout form errors (auditing-checkout).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Choosing payment methods

The wrong method loses buyers, ships goods before money arrives, or cannot renew. Choose by method properties and local habit, then measure settled money.

## Light path

One country, one model: give two methods from the table, the reason, the main risk, and the question to ask the provider. Mark as verify. Stop.

Moving processor: use [references/migration.md](references/migration.md).

## Ask

- Countries, ticket size, one-off or recurring, who the buyer is.
- Refund policy, when goods or access are delivered, dispute history.
- Current methods with attempts, successes, refunds, disputes by country.
- Monthly volume, accounting currency, who reconciles.

## Method properties (Stripe for cards, wallets, debits, redirects, transfers, vouchers; other cells are house notes; verify per country)

| Method | Recurring | Disputes | Watch |
|---|---|---|---|
| Card | yes | highest | failures, expiry |
| Wallet | often | lower | device support |
| Bank debit | yes | lowest of these three | slow, can return |
| Bank redirect | usually no | low | approval step |
| Bank transfer | no | none | matching payments |
| Cash voucher | no | none | no refund by voucher, expiry |
| Pay later | no | varies | cost, rules |
| Real-time payment | varies | low | refunds are separate |

## Model fit (Stripe)

- E-commerce: cards, wallets, redirects, pay-later, real-time.
- On-demand: cards, wallets, real-time.
- SaaS: cards, wallets, debits.
- Services and invoices: cards, debits, transfers, real-time.

## Procedure

1. List country, ticket, recurrence, refund, delivery timing, dispute risk.
2. Remove methods whose properties break the model (no recurrence, delayed proof).
3. Add verified local favourites, one or two per country.
4. Design delayed confirmation: what the customer sees, when goods move, what happens if money never arrives.
5. Design refunds for each method before launch.
6. Choose automatic charge or reminder invoice by local custom.
7. US bank debit (ACH): verify account, check balance and risk, small test deposits as a fallback. It may take four business days and still return. Account access does not prove funds.
8. Compare gateways on verification, checkout, fraud tools, all money directions, foreign methods, integrations, export of card data.
9. A/B test by settled margin per visitor, not attempts.
10. Review quarterly.

Formula: attempts × success × margin − fees − disputes − cost of delay and matching. For subscriptions add losses from failed renewals.

## Decision rules

- Low volume: flat fees. High volume: tiered fees (Stripe).
- Never ship on a pending debit or transfer unless you accept the loss.
- Stablecoins (tokens tied to a currency): consider only with customers who are blocked or pay across borders. Test the net-new share. Stripe says stablecoin payers are twice as likely to be net new (vendor, verify). Law and accounting are not covered.
- Example lifts are vendor claims: iDEAL raised Dutch volume 79% for three Hong Kong firms; a missing method may cost up to 13%; ACH may save up to 70%. Use them to choose tests, not to forecast.

## International starting points (verify each)

- Brazil, Indonesia: reminder invoices are normal.
- Mexico, Indonesia: cash vouchers.
- Germany, Malaysia: bank methods.
- Netherlands: iDEAL.
- France, Japan: local card schemes.
- China: wallets about 54%, UnionPay about 20%.
- Remote reports paying contractors in 68 countries by stablecoin (example).

## Mistakes to check for

- Every method switched on at once.
- Shipping before payment is final.
- No way to refund a voucher.
- A subscription built on a method that cannot renew.
- Fees compared without disputes, staff time and failed renewals.
- Only the vendor's evidence.

## Output

1. Matrix: country × model, primary and second method, reason, risk, status verified or not.
2. Operations notes: confirmation, refund, matching.
3. A/B plan by settled margin.
4. Provider question list.
5. Migration plan if asked.

## Stop

Do not open accounts, switch processors or move money. Licensing, sanctions, stablecoin, tax and consumer-credit rules need counsel and the provider's written answer; not reviewed by a lawyer or CPA.

## Sources

- [Types of payment methods](https://stripe.com/guides/payment-methods): properties, model fit. [ACH in the US](https://stripe.com/guides/ach-payments-us): bank debit. [European checkouts 2020](https://stripe.com/guides/european-checkouts-in-2020): method impact.
- [Choosing a gateway](https://stripe.com/guides/payment-gateway-selection): comparison. [Stablecoin strategy](https://stripe.com/guides/why-your-business-needs-a-stablecoin-strategy): claims.
- All are Stripe, which sells these services. Formula additions and stop rules are house rules.
