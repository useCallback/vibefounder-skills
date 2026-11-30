---
name: planning-app-web-checkout
description: Plans an app-to-web purchase flow with a platform-rule gate, break-even conversion math, flow design, test and a decision on who is merchant of record. Use when a mobile founder asks "can I charge on the web and save app store fees", "design the app to web checkout test", "how much conversion can we lose and still win" or "should we use a merchant of record". Not for general checkout audits (auditing-checkout).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Planning app web checkout

Web checkout can save store fees, lose more buyers than it saves, or break platform rules that change often. Check permission first, then the break-even.

## Light path

Break-even only. With store fee `s` and full web cost rate `w` (payment, tax handling, support, refunds), the web flow must keep at least `(1 − s) ÷ (1 − w)` of the in-app conversion rate.
Example: s = 30%, w = 10% gives 0.70 ÷ 0.90 = 78%. Below that, stay in-app. State that rules must be checked first.

## Ask

- Platforms, store countries, share of revenue by country.
- Exact store fee paid today, including small-business programmes.
- Subscription or one-off; price; trial.
- Number of existing store subscribers.
- How a user signs in, on the app and on the web.
- Who handles tax, refunds and disputes now.

## Gate: rules today

1. Open the current Apple and Google policies, and any enrolment pages, on the day of planning. Save links and dates.
2. Record per country: allowed or not, link or native, enrolment, any fee on linked purchases, required wording.
3. The Stripe guide described: iOS links only for the US store and only in an external browser; Android US options from October 2025; a December 2025 court decision that left a future Apple fee possible. All may have changed. Verify before any work.
4. Not permitted, or unclear: stop for that country.

## Procedure

1. Complete the gate table.
2. Compute break-even, including a possible future link fee. Run three cases.
3. Choose external link, or the Android native option.
4. Keep product choice in the app. Leave the app only at payment.
5. Carry identity: the web page must know the user without a new login. Use a short-lived token, never the password.
6. Show brand, product, price, tax and renewal terms on the first web screen.
7. Put the wallet first (Apple Pay or Google Pay). Few fields.
8. Return to the app with a clear result, and unlock access from the server record.
9. Handle failure: closed browser, slow confirmation, paid but not unlocked.
10. Decide who sells legally. A merchant of record is a company that becomes the seller and handles tax, refunds and disputes for a fee. Compare with doing it yourself.
11. Test on new and high-intent customers first. Random groups: store only, web only, both.
12. Track separately: link shown, tapped, checkout opened, paid, refunded, renewed at 30 and 90 days.

## Decision rules

- Net revenue per 1,000 offered = price × conversion × 1,000 − platform fee − payment, tax, refund and support cost. Compare groups on this, after refunds and first renewal.
- **Web only or both?** Web only saves most; both protects conversion. The sources do not settle it. Run the cohort test.
- A specific saving in the text worked better than a vague label, says the guide. Only state a real price difference.
- "Up to 90% of fees saved" is Stripe's claim.
- Existing store subscriptions cannot be exported. Leave them until they lapse or the person chooses to change; never risk billing twice.

## Mistakes to check for

- Embedded web view on iOS where an external browser is required.
- Forgetting tax and refund duties once the store no longer handles them.
- No wallet button. Extra screens.
- Counting link taps as success.
- Comparing web buyers, who chose to leave the app, with everyone else. Randomise before the offer.
- Hiding that the store option exists, where rules or fairness require showing it.

## International

Permission differs by store country, not by company country. Local consumer, tax and subscription-cancellation rules follow the buyer. A US-only start is simpler only if enough revenue is there.

## Output

1. Gate table: country, platform, rule, link, date checked, status.
2. Break-even with three cases.
3. Flow: screens, identity handover, failure states.
4. Seller decision: self or merchant of record, cost and duties.
5. Test plan and metrics.
6. Plan for existing subscribers.

## Stop

Do not submit builds, enrol or change billing. Platform contracts, sales tax and consumer law need counsel and an accountant; not reviewed by a lawyer or CPA. If the rule status is unclear, the plan is a draft only.

## Sources

- [App developer checkout](https://stripe.com/guides/how-app-developers-can-reduce-fees-and-create-an-optimized-checkout), Stripe (sells this service): flow, test, rule summary, fee claim.
- Break-even formula, gate table and randomising advice are house rules.
