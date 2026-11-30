---
name: designing-pricing-tiers
description: Designs free, pro, team and enterprise tiers from the user's journey, with unit, gates, monetization trigger and a back-test for bill shock. Use when a founder asks "design our free and paid plans", "what should be gated", "when do we monetize free users", "what unit do we charge on" or "would this new pricing shock current customers". Not for rewriting the page (tearing-down-pricing-pages) or single quotes (pricing-b2b-deals).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Designing pricing tiers

Tiers are easy to add and hard to remove. Start with two, tied to real steps in the user's journey, and check real bills before launch.

## Light path

Before launch or under 50 users: one free or trial tier and one paid tier. Name the moment a user needs the second. One unit. Stop.

## Ask

- Who uses it alone, at work, in a team, across an organisation? Counts for each.
- Whose budget pays at each step?
- What features or limits do people ask for before paying?
- Use per customer last month and current bill.
- Open source or self-hosted parts.
- Cash and runway.

## Procedure

1. Map casual, professional, team, organisation. Write what changes at each step.
2. Name the budget at each step.
3. Label each tier's job: awareness, qualification, or revenue. A tier with no job is removed.
4. Start with two tiers.
5. Choose the unit: use, if value grows with use; seats, if value grows with people; otherwise what customers are used to.
6. Reject a unit that taxes spreading, such as a seat fee on viewers.
7. Choose gates that match the next step: sharing, roles, audit log, single sign-on, support level.
8. Set the trigger for charging: repeated use in a core group, a clear paid boundary, or customers asking for a contract.
9. Back-test real usage with `references/calculation.md`. Read total change, customers per plan, and the bill-shock list.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
10. Contact plan (draft) for each shocked customer: transition, cap, or old price until a date.
11. Test on a subset of new customers. Then roll out.
12. Point sales at accounts already using the product heavily, not at strangers.

## Decision rules

- Monetise when there is a trigger, not because a year passed (Jennifer Li and Martin Casado, a16z).
- Open source: free plus "call us" first; a team tier when the hosted product launches.
- Discovery of value tiers can come from users: rising use at one company across teams marks the organisation tier.
- The price level is easy to change; the metric is not (Databricks material).
- Back-test output assumes that nobody leaves or changes use. Repeat it without the five largest customers.

**Charge later or at once?** a16z, and Databricks over three years, delayed. Sentry and YC charged early. Condition: funding, and an organic growth engine that charging would slow. See deciding-when-to-charge.

**Do free users convert?** David Cramer: Sentry's self-hosters never did. Tristan Handy: dbt's use helped land enterprises. Condition: does the buyer gain from hosted scale and complexity?

Examples, not benchmarks: one infrastructure company grew self-serve 7% a month for two years; enterprise overtook at about $10M yearly revenue and was 70% at $15M. Another moved at $2M. dbt's self-serve took it to about $10M, then weakened without an enterprise story. GitHub's $5,000 per 20 seats limited demand.

## Failure modes (Casado)

1. Every segment served at once.
2. Top-down sales that ignore existing users.
3. Users who cannot lead you to buyers.
4. So much free that nothing is left to sell.
5. Sales hired faster than the user base grows.
6. Charging in a way that makes the loved part unpleasant.

Check each; write yes, no, or unknown.

## Mistakes to check for

- Unlimited in a low tier.
- Three tiers launched with no users in two of them.
- A cap that stops work with no warning.
- Free limits so low that nobody reaches value.
- Security features used as a hostage for tiny customers: consider basic safety for all.
- Changing unit and price in one release.
- Moving existing customers without notice, or hiding the old plan.

## International

Purchasing power differs. Local prices can be fair, but decide the rule (billing country), and expect people to compare. Taxes shown or excluded by local custom. Enterprise gates such as data location can be legal needs in some countries.

## Output

1. Journey map with budgets.
2. Tier table: job, who, price, unit, included, gates.
3. Trigger for charging and date of review.
4. Back-test result: revenue change, shock list, customers with no plan.
5. Transition drafts and rollout order.

## Stop

Without use data, deliver a labelled draft and a list of what to log. Do not change live billing. Consumer and contract rules for existing customers: not reviewed by a lawyer.

## Sources

- [Bottom-up pricing and packaging](https://a16z.com/bottom-up-pricing-packaging-let-the-user-journey-be-your-guide/), Jennifer Li and Martin Casado 2021: journey, tiers, triggers.
- [New era of B2B](https://a16z.com/growth-sales-and-a-new-era-of-b2b/), Martin Casado 2019: failure modes.
- [dbt Labs' path](https://review.firstround.com/dbt-labs-path-to-product-market-fit/), Tristan Handy; [Sentry's path](https://review.firstround.com/sentrys-path-to-product-market-fit/), David Cramer: disagreement.
- [Databricks CRO](https://www.saastr.com/top-10-learnings-from-databricks-cro-ron-gabrisko-on-scaling-sales-from-under-1m-to-a-200b-company/), Ron Gabrisko: metric choice.
