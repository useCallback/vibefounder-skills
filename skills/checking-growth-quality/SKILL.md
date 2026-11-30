---
name: checking-growth-quality
description: Produces a scorecard showing whether user growth is earned or bought, which channels make money, whether referral rewards replace free signups, and how to leave an ad auction when CAC keeps rising. Use when a founder asks "is our growth real", "which channel actually makes money", "our CAC keeps climbing", "are referral rewards cannibalising organic" or "should we sell through agents or partners instead of ads". Not for a single new channel test (testing-growth-channels).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Checking growth quality

Bought growth looks like real growth until the money stops. This separates the two and plans an exit from rising ad costs. CAC is customer acquisition cost.

## Light path

Founder gives signups by source: compute the share that cost nothing, count paid referrals as paid, and compare with the organic rule below. Name the one channel to check first. Stop.

## Ask

- New users by source per month, and how source is recorded.
- All spend per channel, including referral rewards.
- Retained, paying users per channel; revenue and each variable cost per customer.
- Referral terms and any fraud seen.
- NPS question wording, sample and timing. NPS = % scoring 9-10 minus % scoring 0-6 on "would you recommend".

## Procedure

1. Store source on the user record forever: link tags plus a "how did you hear of us" question. Elaborate attribution is not needed.
2. Move referral signups with a reward into paid.
3. CAC per channel = channel spend ÷ active, paying, retained users from it.
4. Contribution per customer = revenue minus each variable cost. Compare channels and cohorts.
5. Compute organic share.
6. Run NPS with a fixed question, sample and moment. Ask why. Fix what detractors repeat.
7. Holdout: switch referral rewards off in some cities or weeks. If signups barely fall, rewards were paying for people who would have come.
8. Check fraud: same device, same card, self-referral, rewards claimed with no use.
9. Plot CAC and contribution per customer by channel and month. Extend the lines to the month they meet. That is the date the channel stops paying.
10. Decide: keep, cap or stop each channel.

## If CAC keeps rising

1. Check four possible edges: cheaper capital, more value per lead, lower cost structure, a channel with no auction. Joe Schmidt (a16z) argues most startups have only the last.
2. Ask where this kind of product is already sold.
3. Choose the route:
   - partner does not want to be in your business: B2B2C, where the partner sells you to its customers;
   - partner wants the business and has reason to adopt: white-label B2B;
   - neither: your own consumer placement.
4. Pay partners on conversion, so CAC is budgeted.
5. Pilot charter: one generalist, one engineer, own code and resources, a dated proof point, and the funding it unlocks.
6. Work out the partner's economics: margin, and a reason to talk to its clients.
7. Trusted advisers are the strongest partners when they use it for clients. Bill.com reported 4,000 accounting firms, with over half of customers and 45% of revenue coming through accountants (2020, example).

## Decision rules

- Organic share (Tom Blomfield, consumer): 80%+ best, 50/50 acceptable, lower worrying. He says benchmarks vary by company.
- NPS floor of +50 for a new consumer product (Blomfield). Never compare across collection methods; Grouper's dropped 20 points after a change in method.
- 15% a month is about 5x a year; 10% is about 3x.
- Unit economics positive before scale.
- **Can targeting fix CAC?** Kai Stinchcombe (True Link), in line with Paul Graham: the right niche and product lower CAC. Schmidt: no lasting edge in paid marketing; add structural channels. Condition: whether you can avoid the auction by choosing an audience others ignore.
- Without a better product, partner margin also erodes (Schmidt).

## Mistakes to check for

- A cheap channel with negative value: a money-saving blog sent Monzo users who cost more in cash-machine fees than they earned.
- A referral scheme open to gaming: one user reportedly lived on Zipcar credits for a year using search ads.
- Changing how NPS is collected, then celebrating.
- Vertical integration that only restarts the same race.
- A new channel unit waiting for the core team's engineers.
- Underfunding or overstaffing the pilot.

## International

Compute each country alone. Monzo (UK) reached 1M customers before buying ads, by Blomfield's account; that is one company.

## Output

1. Scorecard: growth, organic share, CAC to retained payer by channel, contribution, NPS with method.
2. Channels to keep, cap, stop, with the number that decided.
3. Holdout plan: where, how long, what difference matters.
4. If needed: erosion date, route comparison, pilot charter with go and no-go.

## Stop

Do not change rewards or contact partners; draft only. Partner contracts, insurance and financial products need a lawyer and may need licences; not reviewed by a lawyer.

## Sources

- [Consumer startup metrics](https://www.ycombinator.com/library/KT-consumer-startup-metrics), Tom Blomfield, YC, ex Monzo: scorecard, thresholds, cases.
- [Escaping hell's flywheel](https://a16z.com/escaping-hells-flywheel-building-non-inflationary-distribution-channels/), Joe Schmidt, a16z 2022: edges, routes, pilot.
- [Distribution trumps product](https://a16z.com/when-distribution-trumps-product/), Seema Amble, a16z 2020: adviser channel.
- [True Link interview](https://www.ycombinator.com/library/Ju-garry-s-channel-an-interview-with-kai-stinchcombe-founder-of-true-link-financial), Kai Stinchcombe: niche CAC.
