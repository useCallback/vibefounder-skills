---
name: auditing-pricing-performance
description: Analyses past deals with fixed formulas to show price realization, discount scatter and outliers, then writes discount bands, a repricing list and an increase test. Use when a founder asks "is our pricing working", "clean up random discounts", "which customers should we reprice", "can we raise prices for existing customers" or "audit our deal CSV". Not for quoting a new deal (pricing-b2b-deals).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Auditing pricing performance

Discounts given one by one become the real price, and nobody sees it. Put every deal on one page before changing anything.

## Light path

Fewer than 15 deals: list them sorted by discount, with segment and reason. Name three outliers and one preset rule for new deals. No statistics.

## Ask

- Deal export: name or code, segment, list price, paid price, outcome, days to close. Same yearly basis.
- Who approved each discount, and why.
- Price changes made and their dates.
- Churn after each change.
- Contract terms that limit price changes.
- Stage: before product-market fit, early growth, or later.

## Procedure

1. Clean the export to `deal,segment,list,paid,outcome,cycle_days`. `outcome` is won, lost or open. Use codes instead of names. Include free and pilot deals, paid = 0 or the pilot price, and mark them.
2. Calculate with `references/calculation.md`, segment by segment. The outlier gap is 15 points unless the founder sets another.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. Read realization (money paid ÷ list), the range of discounts, and outliers per segment.
4. Plot paid price against size within a segment. Similar customers should sit close together.
5. Compare days to close, contract changes and escalations before and after the last price change.
6. Hold pricing-only talks with five customers each quarter. Check competitors.
7. Choose the diagnosis below.
8. Test an increase on a few new customers, or on a small set of low-risk existing ones. Watch churn for a full billing cycle.
9. Fix outliers: a dated step-up with something real in return, or a written exception with an owner and expiry.
10. Write preset bands: who may give what, for which exchange.
11. Give notice, or exempt existing customers. Put price review on a calendar with an owner.

## Decision rules (Andrusko and Amble, a16z, unless noted)

| Pattern | Likely meaning | First step |
|---|---|---|
| Discount always above 50% | list is too high | lower list, remove discounts |
| Discounts scattered | ad hoc | bands and one approver |
| Long cycles, many escalations | perhaps too high, or wrong buyer | five buyer talks |
| Low churn after repeated rises | unused willingness to pay | another small test |
| All sign fast at list | too low (pricing-b2b-deals) | raise for new deals |

- By stage: before fit, price for adoption; in early growth, for repeatability; later, capture more of the value (from about a third toward one half or two thirds).
- Trade each concession for something: commitment, reference, prepayment. Otherwise it becomes the standard; larger teams use a deal desk, one place that approves exceptions.
- Public explanation: Square moved from 2.75% to 2.65% + 10c in 2019 and explained it (verify). Netflix has raised repeatedly. Both are large brands.
- Roll changes to new customers first (Stripe).
- Grandfathering, letting old customers keep old prices: Paul Graham says guess, protect existing users, do not worry. Condition: use it when the old group is small or is your reputation; set an end date if cost per use grows.

## Repricing letter: required parts

What changes and when; why, in true terms; what they keep or gain; options including a smaller plan or leaving; a person to ask. No false deadline. Notice at least as long as the contract and law require.

## Mistakes to check for

- Judging price from lost deals only.
- Sweetheart deals that never end.
- A special price reaching a peer. Assume it will.
- Mixing yearly and monthly amounts, or currencies.
- Removing free deals from the data.
- Raising price and changing packaging in the same test.
- Statistics from under 8 won deals in a segment; the calculation warns you.
- Using data about customers' private situation to charge them more.

## International

Separate currency moves from discounts: convert at the rate on the signing date. Expect local list prices. Some countries limit changes to existing consumer contracts; list questions for counsel.

## Output

1. Table per segment: deals, realization, median discount, range, over 50%.
2. Outlier list with reason and proposed fix.
3. Diagnosis and what else could explain it.
4. Discount bands with approver.
5. Increase test: group, size, metric, stop rule, date.
6. Review owner and cadence.

## Stop

Do not change prices or write to customers; draft only. Contract limits, consumer law and equal-treatment questions need counsel; not reviewed by a lawyer.

## Sources

- [B2B fintech pricing journey](https://a16z.com/the-b2b-fintech-pricing-journey/), Marc Andrusko and Seema Amble: tests, stages.
- [Business models](https://www.ycombinator.com/library/Gh-yc-guide-to-business-models), Aaron Epstein, YC: raising prices.
- [Pricing AI products](https://stripe.com/guides/pricing-ai-products-lessons-from-leading-ai-companies), Stripe: rollout order.
- [Conversation with Paul Graham](https://www.youtube.com/watch?v=4WO5kJChg3w): grandfathering.
- Letter parts, sample limit and gap are house rules.
