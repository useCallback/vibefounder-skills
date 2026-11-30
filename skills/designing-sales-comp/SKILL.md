---
name: designing-sales-comp
description: Designs or stress-tests a commission plan with at most two metrics, simulated payouts at low, full and extreme results, and a list of harmful incentives, or says no variable pay yet. Use when a founder says commission plan for two reps, will this comp plan backfire, pay on bookings or usage, what if a rep lands a giant deal. Not for headcount planning (planning-sales-capacity) or equity grants.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Designing sales comp

Sellers do what the plan pays for, including things you did not mean. Simulate before signing.

## Light path

Existing plan: run the calculation, show five cases and the two worst incentives. Suggest one change.

## Ask

- Deal size, cycle, sellers, how predictable results are, gross margin, when cash arrives, churn.
- Base, variable, quota, accelerators, existing promises in writing, country.
- Missing values stay blank; do not invent market pay.

## Procedure

1. Is the sale predictable? If not, consider no variable pay yet.
2. Choose the value metric tied to revenue that the seller controls. Two metrics at most.
3. Set quota from observed output, not from the target.
4. Write rate and tiers. Calculate the cases with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Read 1%, 50%, 100%, 300% and giant-deal cases. Explain every flag.
6. Add retention, usage or cash timing. Run again with churn and clawback (recovery of paid commission).
7. Write how each person could earn more while hurting the company.
8. Run a shadow quarter: calculate but do not change pay.
9. Publish guardrails: split deals, refunds, territory changes, windfalls, mid-year change.
10. Counsel and payroll review before use. Revisit per segment.

Checkpoint: if a seller cannot compute their pay on paper, simplify.

## Decision rules

- **Variable or not?** Stripe in its first year: about 10 sellers without variable pay. Horowitz: no prize, no fight. Separator: before repeatability, experiment; after it, variable.
- **Early rates.** SaaStr: 50-100% of first closes in months 1-3, then 20-25%. That suits a tiny team with high margin; check cash.
- **Split.** Most plans are 50/50 base and variable. A 70/30 plan with a team quota failed at one company, through free-riding.
- **Attainment.** Okta aimed for about 90% delivery of quota. One company.
- **Cap.** No cap where unit economics work (a16z). If a giant deal breaks cash, use a windfall clause with counsel.
- **Usage business.** Pay on realised use, with part on an early lead measure. Peets and Degnan: pay on committed yearly contracts, with part tied to consumption. Separator: can the seller influence adoption?
- **Quota period.** Monthly for $20-30k phone deals; not for $500k deals.
- **Draw** (advance on commission): only if recovery and cash plan support it, and law allows.
- **Change during the year?** Peets and Degnan want individual outcome pay; Grosser finds yearly plans too rigid as products change. Separator: keep outcome pay, reserve a lawful, clear way to adjust.
- **Bookings or revenue?** Checkr moved from bookings to revenue. Use revenue when signed customers fail to start.

## Mistakes to check for

- Paying on bookings that never go live.
- Giant payout, then the seller leaves before renewal.
- Commission due before cash arrives.
- A metric too wide to influence. Team quota free-riding.
- Copying a large firm's plan.

## Examples

A Snowflake seller earned about $1M on one deal, then left facing a renewal quota. Okta and Stripe numbers are single cases too.

## International founders

Commission can be legally earned wages; clawbacks, caps and changes are restricted in many places. Verify per country and US state.

## Output

1. Plan on one page: metric, base, variable, quota, tiers, timing, adjustments.
2. Case table with flags explained.
3. Harmful-incentive list with the guard for each.
4. Cash view: commission due versus cash collected.
5. Shadow-quarter template and review date.
6. Questions for counsel and payroll.

## Stop

- Not reviewed by a lawyer or CPA. Wage law decides what can be recovered or changed.
- Do not announce or apply the plan; draft only.

## Sources

- [Meka Asonye and others, First Round GTM lessons](https://review.firstround.com/this-gtm-leader-turned-investor-crowdsources-early-lessons-from-stripe-figma-and-more/) and [a16z: Adding Top Down Sales](https://a16z.com/the-20m-to-500m-question-adding-top-down-sales/) - early no-variable, splits, usage
- [SaaStr: first sales team](https://www.saastr.com/8-steps-to-building-your-first-sales-team/) - early rates; [a16z: 16 selling questions (2020)](https://a16z.com/16-questions-for-selling-in-covid-19/) - quota delivery, caps, draws
- [Chris Degnan, ex Snowflake CRO (First Round)](https://review.firstround.com/executive-function-chris-degnan-cro-snowflake/) - giant deal, Snowflake; [Lindsey Scrase, Checkr COO](https://review.firstround.com/what-startups-get-wrong-about-enterprise-lindsey-scrase-coo-checkr/) - bookings to revenue
- [Chad Peets and Chris Degnan (they sell team-building services)](https://www.youtube.com/watch?v=vRPBhik_AXU) and [Jeanne DeWitt Grosser, Vercel COO (promotes Vercel)](https://www.youtube.com/watch?v=RmnWHz8HD74) - committed contracts, mid-year dispute
