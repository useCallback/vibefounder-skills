---
name: setting-growth-targets
description: Produces a one-page KPI sheet with one primary metric, guardrails against gaming, a weekly target path, the current bottleneck and a cut list. Use when a founder says "pick our one metric", "what weekly growth gets us to $5k MRR", "is 4% a week good", "how could this KPI be gamed", "conversion rose but revenue did not" or "am I working on the right things". Not for metric definitions and SQL (defining-startup-metrics) or a full revenue forecast (building-revenue-models).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Setting growth targets

Teams drift when they track many numbers, or chase one number that can rise without the business improving. This produces one number, its guards and a weekly path. KPI means key performance indicator.

## Light path

Founder only wants the math: use `references/calculation.md` and give the weekly rate plus one sentence on whether past weeks came near it. The same file converts weekly, monthly and yearly, and reads actual rates. Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.

## Ask

Stage (pre-launch, launched, about $1M yearly revenue); how the company earns or will earn; last 8 weekly values of the candidate metric; the next milestone and its date; runway; what each founder did last week.

## Procedure

1. **Choose the primary metric.** It must show value delivered, recur, and be usable weekly.
   - Launched: revenue, for nearly every company.
   - Pre-launch: weeks to launch, or user conversations.
   - Ad-funded or strong network effect: active users, strictly defined.
   - Marketplace: one shared event, such as nights or trips.
   - Long-cycle enterprise, hardware, bio: signed letters of intent, funnel stages, technical milestones.
2. **Add 3 to 5 secondary metrics** that would expose cheating: retention, payback, margin.
3. **Attack it.** List every way to raise the metric without the outcome. Keep only the few guards that matter, each with a floor. Too many guards and nothing moves; too few and you get the wrong thing.
4. **Freeze definitions.** If a target changes, keep the old one visible and write why.
5. **Set the target twice.** Top-down: milestone backed into a weekly rate with the calculation. Bottom-up: what is doable next week; what you would do with unlimited money, and a cheap version of that. Reconcile the two.
6. From zero customers, use counts: 1, 2, 4, 8.
7. **Label it:** must-hit, trigger for a change of plan, or stretch.
8. Time-box: one absolute goal in about 10 weeks, forward graph posted where the team sees it (Adora Cheung).
9. **Name one bottleneck.** List ideas without starting any. Rank by chance of success, then time. Pick two.
10. **Audit last week.** Keep the direct path. Cut passive investor coffees, most conferences, arbitrary technical milestones, paperwork polishing.
11. Each week compare predicted with actual. Flat: ask why until the cause is a thing you can change.
12. After one period, plot the metric beside sales or customer outcome. If they diverge, fix the metric.

## Decision rules

| Context | Number | Who |
|---|---|---|
| YC batch company, weekly | 5-7% good, 10% exceptional, 1% not figured out | Paul Graham |
| YC demo-day cluster | 20-50% a month | Cheung |
| Consumer, monthly | 15% good, 10% okay, 5% unlikely to break out | Tom Blomfield |
| Funded SaaS from about $1M yearly | triple, triple, double, double, double | Stripe Atlas |
| Bootstrapped | 10-20% a year can be very good | Stripe Atlas |

- All dated and venture-biased; verify, and use only the matching row.
- 1% a week is 1.7x a year; 5% is 12.6x. Growth continues only as far as market and retention allow.
- A constant number of new customers is a falling growth rate.
- One or two missed weeks are fine if explained (Cheung). Avoid paid growth early.
- Payback matters early, lifetime value to acquisition cost later.
- If two options feel impossible to separate, they are close. Pick one.

**One number or many?** YC advises one; Jeff James Martin (Techstars) wants co-built targets at several levels plus OKRs. Condition: headcount. For larger teams, Nik Storonsky (Revolut) cascades five or six yearly numbers to individuals with a quarterly review.

**Revenue or something deeper?** YC insists on revenue for ordinary B2B; Alex Schultz says almost any correlated deep metric works for a network product if the leader holds everyone to it.

**Conservative or ambitious?** Conservative for promises to investors, ambitious internally. Never show two versions as the same thing.

## Mistakes to check for

- Goods sold bought with rebates; signups inflated by paid promotion.
- Definition changed when it disappoints.
- Counting free users who will never be the paying users. Scribd lost over 90% of users when it began charging in year five, and then had a business.
- Two hard metrics optimised at once (Rickshaw stalled this way).
- Building features for 150 users while acquisition is dead.
- Goals that fight each other.

Examples: Super Daily replaced signups with customers having 5+ orders, and found a missing milk brand was blocking purchase. eBay search raised item conversion for six months with flat sales; adding price raised sales but promoted weak sellers; price plus a trust guard took 12-18 months (Christopher Payne).

## International

Local currency swings can fake growth. Report the primary metric in constant currency. A Middle East neobank cited by YC grew transaction value 50% every two weeks with flat revenue.

## Output

KPI sheet: primary metric and definition; guards with floors; ways it could be gamed; target label and weekly path table; bottleneck; two ranked experiments; cut list; review date.

## Stop

No history and no customers: give counts, not rates. Do not promise a growth rate to investors on the founder's behalf.

## Sources

- [KPIs and goals](https://www.ycombinator.com/library/Iu-setting-kpis-and-goals), Divya Bhat, YC, and [Adora Cheung's talk](https://www.youtube.com/watch?v=lL6GdUHIBsM): procedure, Super Daily.
- [Startup = growth](https://www.ycombinator.com/library/8s-startup-growth), Paul Graham: rates.
- [Consumer metrics](https://www.ycombinator.com/library/KT-consumer-startup-metrics) and [key metrics](https://www.ycombinator.com/library/KR-key-startup-metrics), Tom Blomfield.
- [SaaS business](https://stripe.com/guides/atlas/business-of-saas), Stripe Atlas: SaaS rates.
- [Metrics that drive execution](https://www.techstars.com/blog/founder-advice/metrics-that-drive-execution-what-founders-need-to-get-right), Jeff James Martin: labels.
- [Scaling DoorDash](https://review.firstround.com/scaling-doordash-to-market-dominance-christopher-payne-former-coo-doordash/), Christopher Payne: eBay. [Growth](https://www.ycombinator.com/library/dU-how-to-start-a-startup-growth), Alex Schultz. [Revolut founder](https://www.youtube.com/watch?v=IXubBqd8uXs), Nik Storonsky.
