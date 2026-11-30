---
name: testing-growth-channels
description: Designs a one-week test of a single growth channel and calculates CAC, payback and the cash needed to buy customers that way, by segment. Use when a founder asks "which channel should I test this week", "calculate CAC and payback", "can we afford these ads", "the LTV looks great but cash is falling" or "should we run paid now". Not for recruiting the first users by hand (recruiting-first-users) or judging whether growth is real (checking-growth-quality).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Testing growth channels

Companies fail with good lifetime value on paper because cash leaves today and returns in a year. Test one channel at a time and check the cash hole. CAC is customer acquisition cost.

## Light path

Founder has spend, customers and monthly receipts for one channel: use `references/calculation.md`, give CAC, payback month and the hole after month one. Example from Adora Cheung: $300 value over 12 months, $100 in month one, $200 CAC leaves a $100 hole.

## Ask

1. Number of retained users. Under about 500, Gustaf Alstromer says skip channels and recruit by hand.
2. Does retention flatten? (diagnosing-retention)
3. How do people find or hear of such a product today?
4. Revenue per customer by month, minus variable cost, refunds and leavers.
5. Cash available for the test and the most you accept losing.
6. Who can give one full week.

## Match behaviour to channel (Alstromer)

| Customer behaviour | First channel to test |
|---|---|
| Rare need, searched when it happens | Search |
| Already talked about | Referral |
| Better with other people | Invites, viral |
| Buyers can be listed | Direct sales |
| High lifetime value | Paid |

No paid channel without revenue.

## Procedure

1. Choose one channel. Write the hypothesis: who, message, expected cost per customer, and the number that would stop it.
2. Name one owner for a full week.
3. Instrument before spending: source kept forever on the user record, conversion to value, net receipts. Ask new users where they heard of you.
4. Segment from the start: country, customer type, device. Never average.
5. Run the week. Change only one thing at a time.
6. Compute CAC from all cost, including wages and tools. For ads alone, CAC = cost per click ÷ click-to-customer rate.
7. Calculate with `references/calculation.md`. Include customers bought per month to see the cash the program needs.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
8. Judge with both tests below.
9. Winner: work it until cost rises. Loser: shelve with its numbers and the economics that would reopen it.
10. Repeat with the next channel. Revisit the shelf when price, margin or conversion changes.

## Decision rules

- Lifetime value minus CAC must be above zero AND payback must fit: 3 months is safe, up to 12 for risk lovers, beyond is unsafe (Cheung, 2014). Contracts paid yearly in advance change the timing; model actual receipts.
- Palan (Productboard) uses lifetime value at 3x CAC or more. Use both; payback decides when cash is short.
- Zero customers: CAC is undefined. 0 of 100 does not prove the channel is dead; the true rate may still be up to about 3% (95% bound).
- Referral asks belong just after strong use, not at signup. Test the friend's landing page too (designing-growth-loops).
- Alstromer reports translation and sign-in fixes as large wins at Airbnb (example).
- Homejoy could not outbid national cleaners for ads at first (example). If rivals earn more per customer, find a channel without an auction.

## Mistakes to check for

- Only ad spend in CAC.
- Counting signups, not paying and active customers.
- Trusting the ad platform's own attribution.
- Lifetime value extrapolated from two months.
- Receipts per surviving customer instead of per acquired customer: this hides churn.
- Five channels at once, none with an owner.
- Stopping a test that never reached enough visitors to show the expected rate.

## International

Compute lifetime value and CAC per country. Payment methods and refund habits change receipts; see choosing-payment-methods.

## Output

1. Test card: channel, hypothesis, owner, dates, budget ceiling, stop rule.
2. Table by segment: spend, customers, CAC, receipts by month, payback month, lowest cash.
3. Verdict: continue, stop, or not enough data.
4. Shelf list with reopen conditions.

## Stop

Do not launch ads, spend or message anyone. If the cash low point exceeds what the founder can lose, say so plainly and stop. Check advertising, privacy and anti-spam rules for each country; not reviewed by a lawyer.

## Sources

- [Building, users, growing](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing), Adora Cheung, YC 2014: one-week test, payback limits, Homejoy.
- [Get users and grow](https://www.youtube.com/watch?v=T9ikpoF2GH0), Gustaf Alstromer, YC, ex Airbnb: behaviour to channel, 500-user note.
- [Productboard's path](https://review.firstround.com/productboards-path-to-product-market-fit/), Hubert Palan: 3x ratio.
