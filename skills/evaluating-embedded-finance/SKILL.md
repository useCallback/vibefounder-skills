---
name: evaluating-embedded-finance
description: Produces a go, pilot or stop memo for a software platform considering payments, cards, accounts or customer financing, with lending advantage, economics and compliance questions. Use when a founder says "should our SaaS offer cards or loans", "do we have an underwriting edge", "should we finance our customers", or "plan a financing pilot". Not for lending, licensing or credit decisions.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Evaluating embedded finance

Embedded finance means a platform offers financial products through a licensed partner. Revenue appears early; losses, complaints and legal duties appear later. Most platforms should test one product or none.

## Light path

Ask for one customer cash problem seen in data, and which of the four advantages is real. No clear pair: recommend stop and why.

## Ask

Customer interviews and records on cash pain; existing transaction data and consent; volumes, failures and refunds; countries; provider candidates; staff and support; what the platform can see about repayment; loss tolerance; licences; marketing channels. Use totals, never customer identity or bank data.

## Procedure

1. Interview for the actual event: what ran out, when, what they did, what it cost. Do not pitch.
2. Rank payment, card, account and financing. Choose one to test.
3. Complete the four-part advantage table with evidence.
4. Compare at least two providers: country, product, who is the lender or bank, complaints, data, exit.
5. Build the economics with a stressed case.
6. Prepare compliance questions and marketing text review. Use the exact product term approved by the provider.
7. Pilot one segment with a written maximum loss, dates and stop rule.
8. Track separately: newly eligible, offered, accepted, unfinished, repeat, late, complaint. Compare with similar customers not offered, if the provider allows.

## Four-part lending advantage (Ryan Petersen, Flexport)

| Part | Question | Evidence |
|---|---|---|
| Finding | Is the customer already transacting here? | Active use |
| Underwriting (judging risk) | What do we see that others do not: cost, price, growth, payment record? | Error test on old data |
| Collections | What do we hold if they fail, and at what resale value? | Legal right and sale price |
| Cost of capital | How expensive is our money? | Written quote |

He argues a good lender usually has an edge in one part, and others must offset costly money. One optimistic source. Venture money is an expensive lending fund. Assumed collateral rights must be checked by lawyers in each place.

## Economics

- Platform referral: incremental gross profit - losses - support - compliance.
- Lending: yield - funding cost - losses - servicing; stress the resale value and double the loss rate (house rule).
- Exclude revenue that would have happened anyway. Accepted users are not comparable with refused ones.

## Decision rules

- A merchant cash advance (purchase of future sales) is not called a loan in the source. Do not choose the legal label; ask the provider and counsel.
- Stripe's program figures: at least three contacts, 2.5% banner click rate, offer no more than every 30 days, refill near 85% repaid. Provider-specific marketing targets; verify, and respect consent. If they conflict with customer welfare, use fewer.
- A guide claims 2 to 5 times revenue and 80% repeat use. Promotional, not causal. Use pilot data.
- Example only: one platform reported $788,000 accepted by 167 barbers in 24 hours and 20% acceptance. Flexport Capital claimed 10x growth in a year.
- **Go** only if pain, at least one proved advantage, provider support and positive stressed economics hold. **Pilot** if one is uncertain and the maximum loss is small. Otherwise **stop** (house rule).

## Mistakes to check

- Generic bank feature with no advantage.
- Offer shown to ineligible customers.
- Pushing debt to customers in difficulty.
- Assuming the provider takes every duty, including complaints and data.
- Repeat borrowing counted as success when it may show distress.
- Copying a US bank-partner design abroad.

## International founders

Products, licences, consent, interest rules and sanctions differ by country. Cross-border invoices and customs data can be useful, but data transfer needs review. Check that the founder's own company can contract with the provider.

## Output

1. Pain evidence and chosen product.
2. Advantage table with gaps.
3. Base and stressed economics, all inputs sourced.
4. Provider comparison.
5. Compliance question list by country.
6. Pilot: limit, stop rule, harm and value metrics.
7. Go, pilot or stop. "Not legal, credit or regulatory advice."

## Stop and refer

Any consumer credit, holding customer funds, deposit words, securities, sanctions, vulnerable customers, or lending already started. Do not draft offers to real customers.

## Sources

[Ryan Petersen, Flexport, YC](https://www.ycombinator.com/library/Jo-garry-s-channel-flexport-ceo-ryan-petersen-on-scaling-a-startup-from-zero-to-8b): lending edge. Stripe guides (vendor): [embedded finance](https://stripe.com/guides/introduction-to-banking-as-a-service), [capital program](https://stripe.com/guides/how-platforms-can-grow-their-capital-financing-program).
