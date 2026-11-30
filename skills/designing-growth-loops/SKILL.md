---
name: designing-growth-loops
description: Calculates a product's viral factor K, finds the weakest step, and designs a referral program, invite copy or a transaction loop where each customer brings the next. Use when a founder asks "what is our K-factor", "why does nobody use our referrals", "design a referral program and invite email", "is our product viral" or "make each customer bring the next one". Not for ad channels (testing-growth-channels) or communities (building-community-growth).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Designing growth loops

Founders tune the reward when almost nobody has seen the program, or spread a product people then abandon. Check retention first, then fix the step with the most room.

## Light path

Founder gives four rates: multiply them. K = invites per user × click × signup × share who then invite. Alex Schultz's example: 100 × 10% × 50% × 10% = 0.5. Say which step to test and stop.

## Ask

Whether retention flattens; where users already recommend the product; each step's count for the last month; margin per new customer; reward paid now; who else touches each transaction (payer, payee, guest, recipient).

## Gate

If cohorts go to zero, stop. A loop on a leaking product burns through its market, then growth ends suddenly (Paul Graham). Use diagnosing-retention. Also confirm people recommend you without being asked.

## Procedure: measure

1. Count: active users who saw the program, who sent, invites each, clicks, signups, first purchase or first value.
2. Calculate K, cycles and needed values with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. List the change each step alone would need. Choose the step that is far below plausible and cheapest to change.
4. Describe three qualities: payload (people reached each time), frequency, conversion. Hotmail's signature had a low payload, high frequency; PayPal's waiting money had high conversion (Schultz).
5. Remove friction. Put signup where the click lands.
6. Run one change, then compare new users' retention with other users'.
7. Watch fatigue: the same message works less each time.

## Branch A: referral program (Gustaf Alstromer, ex Airbnb)

1. Fix visibility first: what share of active users saw it?
2. Trigger after a moment of success.
3. Invite copy: sender's name in the subject, one plain value headline, wording of an invitation, the sender's photo and how long they have been a member, a real expiry date if there is one.
4. Test a two-sided credit. Airbnb described $20 for the sender and $40 for the friend (dated example).
5. Pay only where margin covers it and the person would not have come anyway. Test with a holdout (checking-growth-quality).
6. Elena Verna: in B2B, collaboration invites work better than rewards.

## Branch B: the transaction is the loop (Seema Amble, a16z)

1. List every counterparty in a normal transaction.
2. Let them finish their job with a light account. The account must help them now, for example getting paid faster.
3. Connect to the system they already keep records in.
4. Low subscription first; transaction fees as use grows.
5. Recruit trusted advisers who run it for many clients. Order used by Bill.com: customers, then advisers, then banks.
6. Give benchmarks back to users from the data, with permission.
7. Track the share of new accounts from each route.

Branding: adding your name to a partner's flow helps if it raises end-user trust (Plaid). Staying invisible helps if partners fear you as a rival (dLocal refused advertising for merchants, to stay neutral). Decide before selling to partners.

## Decision rules

- Virality spreads the product; a network effect makes it better as more people join. Do not claim one when you have the other (Tom Blomfield).
- K below 1 still helps: each outside user becomes 1 ÷ (1 − K) in total, before fatigue.
- **Required accounts:** a16z praises them; Pete Flint (NFX) says people are tired of pushy loops. Condition: the recipient benefits at once. If not, do not require an account.
- Word of mouth can be enough. Schultz says Facebook grew mostly that way.

## Mistakes to check for

- K above 1 with poor retention.
- Invites trickled over time to fake a smooth curve: leave out.
- False deadlines, auto-importing contacts, sending without the user's clear action: leave out.
- Paid referrals reported as organic.
- A forced account that only serves you.
- Competing with your own customers by pushing your brand into their product.

## International

Consent rules for messages to non-users differ by country and by channel (email, SMS, WhatsApp). List countries and check before launch. Transaction loops that move money may need licences.

## Output

1. Loop table: step, count, rate, source of number.
2. K, cycle time, weakest step, 8-cycle simulation.
3. One experiment: change, metric, stop rule.
4. Invite copy draft (Branch A) or counterparty map and fee ladder (Branch B).
5. Retention gate result.

## Stop

Draft only; send nothing. Messaging consent, payments and data sharing need a local check; not reviewed by a lawyer.

## Sources

- [Growth](https://www.ycombinator.com/library/dU-how-to-start-a-startup-growth), Alex Schultz 2014: K, payload and frequency.
- [Get users and grow](https://www.youtube.com/watch?v=T9ikpoF2GH0), Gustaf Alstromer: referral funnel, copy. [Tactics that never work](https://www.youtube.com/watch?v=IHwS2By9UKM), Elena Verna: B2B invites.
- [Distribution trumps product](https://a16z.com/when-distribution-trumps-product/), Seema Amble 2020; [fintech infrastructure](https://a16z.com/foundations-for-successful-fintech-infrastructure-and-several-tradeoffs-to-consider/), Andrusko and Strange: transaction loops, branding.
- [GTM playbook](https://nfx.com/post/upgraded-gtm-playbook), Pete Flint. [Consumer metrics](https://www.ycombinator.com/library/KT-consumer-startup-metrics), Tom Blomfield. [Startup = growth](https://www.ycombinator.com/library/8s-startup-growth), Paul Graham.
