---
name: auditing-checkout
description: Runs a pass or fail checkout audit by country and device, with evidence, ranked fixes written as engineering tickets, and a local-price test. Use when a founder says "audit our checkout on mobile", "why do buyers drop at payment", "our German or foreign buyers leave", "should we show local currency" or "write checkout tickets". Not for choosing payment methods or a processor (choosing-payment-methods) or failed renewals (recovering-failed-payments).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Auditing checkout

People who already decided to buy leave because the form fights them. Each check below is pass or fail with evidence, so engineers can act.

## Light path

One country, one phone: run checks 1 to 11, list the failures in order of severity, and write three tickets. Stop.

## Ask

- Test-mode access or a staging link. Never use a real card without approval.
- Countries and devices by traffic and by lost checkouts.
- What is sold: one-off, subscription, invoice. Tickets over time.
- Funnel counts: cart, checkout opened, details entered, payment tried, paid.

## Procedure

1. Choose the country and device pairs with the most lost money.
2. Walk from cart to receipt in test mode. Time it. Record the screen, masked.
3. Score the form and mobile checks, then local checks.
4. For each failure write steps to reproduce, device, country, severity (blocks, delays, worries).
5. Estimate lost money: sessions reaching that step × extra drop compared with a passing country or device × average margin. Mark it an upper bound.
6. Write tickets, most money per hour of work first.
7. Fix, then compare the same step for at least two weeks.
8. Test local currency with random assignment; check later churn, not only conversion.

## Form and mobile checks (adapted from Stripe's two studies)

1. Card number checked while typing.
2. Card brand shown.
3. Spaces accepted; digits grouped for reading.
4. Wrong number blocked with a specific message.
5. Expired card blocked.
6. Error says what to do and keeps entered data.
7. Autofill works.
8. Layout fits the phone.
9. Numeric keyboard for numbers.
10. Wallet shown only if usable on this device.
11. Saved card for returning buyers.

## Local checks

- Language, and address fields that fit (UK postcode, US ZIP).
- Currency the same in checkout, renewal and receipt. Any exchange fee disclosed.
- Methods people use there; see choosing-payment-methods.
- Strong customer authentication works (European bank approval step).
- Tax and total shown before payment.
- Promo field does not send people away to search for codes.
- Trust marks true and relevant.
- Subscription can be cancelled without contacting a person.

## Decision rules (all Stripe data, vendor, verify)

- The original study used 11 form and mobile errors. Of 450 European sites in 2020, 58% had three basic errors; 96% were responsive and 12% offered wallets.
- Europe 2022: 62% said they would leave after two minutes; the average was 3.3 minutes. 86% said they were likely to leave without a preferred method. Surveys of intention, not behaviour.
- The 2022 report's title and text give 1.5M and 15M sessions; do not quote either.
- Local currency raised conversion 3.3% in one media and games analysis. Test your own.
- One-click preference differed by country: over 80% in Poland, Sweden, Germany and Spain, 62% France, 57% UK.
- Abandoned carts: one email the same or next day (building-lifecycle-emails).

No source disagreement found; treat vendor conversion claims as reasons to test.

## Mistakes to check for

- Desktop only.
- Translating words while offering foreign methods.
- Showing every method, which hides the useful two.
- Undisclosed exchange cost on renewal.
- Old exchange rates.
- Judging a fix on one week with a campaign running.
- Pre-ticked extras or hidden fees: leave out.

## International

The whole audit is per country. A VPN shows language and methods but not local bank behaviour; ask one native buyer to try in test mode and speak aloud.

## Output

1. Matrix: check × country × device, pass or fail, evidence link.
2. Time to complete per pair.
3. Ranked fixes with money at stake and upper-bound note.
4. Tickets: title, steps, expected, actual, acceptance test.
5. Local-price test: groups, metric, length, later churn check.

## Stop

Use approved test mode; enter no real payment data. Consumer, tax and accessibility law differ by country; list questions, not answers. Not reviewed by a lawyer or CPA.

## Sources

- [European checkouts 2020](https://stripe.com/guides/european-checkouts-in-2020) and [2022](https://stripe.com/guides/state-of-european-checkouts-2022), Stripe (vendor): checks and figures.
- [Local pricing](https://stripe.com/guides/how-local-pricing-affects-subscription-conversion-for-media-entertainment-and-gaming), Stripe (vendor): currency result, churn caution.
- Money-at-stake method is a house rule.
