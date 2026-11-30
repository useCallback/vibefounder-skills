---
name: diagnosing-b2b-fit-level
description: Places a sales-led B2B startup on First Round's four levels of fit, names the one dimension to improve now, checks whether it is stuck, and proposes which of persona, problem, promise or product to change first. Use when a founder says "12 customers and $900k ARR, what level of fit is this", "are we stuck", "is our burn multiple OK for our stage" or "which thing should we change". Includes level and metrics steps. Not for consumer, self-serve or bottom-up products (judging-product-market-fit).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Diagnosing B2B fit level

B2B teams often optimise efficiency before customers are satisfied, or call revenue "fit" when every customer bought a different product.

## Light path

Customers and ARR (annual recurring revenue) only: read the level and say which single dimension matters now: satisfaction at level 1, demand at level 2, efficiency later. Stop.

## Ask

- Confirm: sales-led B2B? If not, use judging-product-market-fit.
- Customers, ARR, months at about this size, team size.
- Net burn and net new ARR for one period; quarter revenue and prior-quarter sales and marketing; ARR movements for one cohort.
- Share of deals from warm introductions; regretted churn (customers you wanted to keep).

## Procedure

1. Find the level and metrics with [references/calculation.md](references/calculation.md). If customers and ARR disagree, look for the cause: one huge account, or many tiny ones.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
2. Read the level table and score satisfaction, demand and efficiency with evidence.
3. Check months at level against the stuck range.
4. Interview five customers one to one: are we a necessity? Would you switch to a rival at half the price?
5. List the four Ps and mark keep or change: persona, problem, promise, product.
6. Test persona, problem and promise before rebuilding the product.
7. Try describing the product in a category that already has a budget.
8. **Checkpoint:** is each new customer easier to win than the last? If not, do not add sellers.

## Decision rules

Thresholds are Todd Jackson's (First Round), an investor's frame: verify before using.

| Level | Customers | ARR | Focus | Signs | Stuck after |
|---|---|---|---|---|---|
| 1 nascent | 3-5 | $0-500k | Satisfaction | Under 10 people; about 20 warm introductions per customer | 6-12 months |
| 2 developing | 5-25 | $500k-5M | Demand | About 10% first call to close without warm introduction; magic number 0.5-0.75; regretted churn at most 10-20%; NRR 100%+; gross margin 50%+; burn multiple at most 5 | 12-18 months |
| 3 strong | 25-100 | $5-25M | Efficiency | One scalable channel; 10%+ referral inbound; margin above 60%; burn multiple 1-3; regretted churn under 10%; NRR above 110% | not given |
| 4 extreme | 100+ | $25M+ | Scale | Conversion above 15%; magic number above 1; payback under 12 months; margin above 80%; burn multiple under 1; NRR above 120% | not given |

- *Magic number:* yearly value of a quarter's revenue gain / previous quarter's sales and marketing cost. *NRR:* net revenue retention. *Burn multiple:* net burn / net new ARR.
- "Interesting" and "no budget now" count as no.
- A slow sales cycle with a low contract value is the worst quadrant.
- Speakers say 60-70% stall at levels 1 or 2, and that level 4 takes four to six years (their estimate).
- A 10% adjustment rarely fixes a company that needs a far larger change.

**Disagreements, kept apart**

- *Measure:* Rusenko uses NPS and return use; Jackson uses sales benchmarks. Branch: how customers buy.
- *Category:* Jackson prefers joining a budgeted category; Verna shows that a new one can explode and calls it rare. Branch: is there a budget line today?

## Mistakes to check for

- Every customer values a different feature: that is consulting.
- Buying demand at a loss.
- ARR as proof of fit, or a single account above half of ARR (house-rule flag).
- Comparing a monthly burn with a yearly ARR gain.
- Presenting an unfinished demo as an existing product. One founder describes doing so; do not.

## Examples, not benchmarks

Vanta did compliance work by hand. Lattice kept the HR buyer, dropped goal-tracking for performance reviews and sold on mock-ups. Plaid kept its bank-link code and changed the rest. Ironclad relabelled itself as contract lifecycle software. Looker modelled client data for 20 to 40 hours and reported about 75% close rates.

## Output

Level and confidence | metrics with inputs | dimension to improve now | yellow flags | 4P table: keep, change, test | three tests in order | date to review.

## Stop and limits

Not accounting or investment advice. Missing inputs stay "not given". If the calculation and the interviews disagree, trust neither until you know why. Next: choosing-pivot-directions or narrowing-icp.

## Sources

- [A Framework for Finding Product-Market Fit (Todd Jackson, First Round)](https://www.youtube.com/watch?v=yc1Uwhfxacs): levels, thresholds, 4P method, cases; the talk promotes a free programme
- [How To Find Product Market Fit (David Rusenko, Weebly)](https://www.youtube.com/watch?v=0LNQxT9LvM0): self-serve measures
- [10 Growth Tactics That Never Work (Elena Verna)](https://www.youtube.com/watch?v=IHwS2By9UKM): Verna's view of growth tactics (category claim as reported in the same notes; verify)
