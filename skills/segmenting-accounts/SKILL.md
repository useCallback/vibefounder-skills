---
name: segmenting-accounts
description: Builds a small account segmentation by how customers buy, with promotion rules and win and penetration table, and decides when to split sales by size or industry. Use when a founder says build our segmentation, which accounts need sales and which self-serve, when do we split startup and enterprise sales, do we need vertical teams, fix customer handoffs. Not for personas or market sizing.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Segmenting accounts

Headcount bands copied from others hide how customers differ in buying. Too many segments for few sellers create handoffs and silence.

## Light path

Give two axes, four boxes, where each current customer falls, and one routing rule.

## Ask

- Customer list: spend, won or lost, size, growth, use, industry, buying steps, support load.
- Team and present handoffs. Attributes visible from outside the customer.
- Small sample: say so; do not extrapolate.

## Procedure

1. List customers and lost deals with the fields above.
2. Find outside-visible attributes tied to spend (correlation is a hint, not proof).
3. Find clusters of repeated wins.
4. Axis 1: buying complexity, often size. Axis 2: growth or value potential.
5. Add one attribute (workload, business model) only if it changes product, proof, buyer or language.
6. Write promote rules: what event moves an account to human handling.
7. Compute per box: n, win rate, penetration, spend. Label why low.
8. Use the same names in product, marketing, sales and support.
9. Compare needs across product, sales, implementation and support; look for divergence.
10. Choose the organisation stage below; forecast mix, ramp and transition risk.

Checkpoint: two people sort ten accounts alone. Under eight matches, rewrite the definitions (house rule).

## Decision rules

- **At most about three attributes** while the team is small (Grosser).
- **Buying definition:** small = one decider; middle = economic and technical buyer; large = committee and procurement.
- **Nothing in common** among customers: not ready to pass selling to others.
- **Mid-market first?** Abel avoids it: mixed motions, thin integration resources. Grosser treats it as normal. Separator: can you serve its integration needs?
- **Low penetration** may be a migration barrier, not missing demand.
- **Organisation stages (Plaid):** one product and motion, generalists; needs diverge, split by size; put all functions under the segment owner; buying differs by industry, add verticals; then horizontal product experts. One owner handles about 80% of a customer's needs. Plaid took years for this; avoid early complexity.
- **Generalist or specialist?** Separator: how far needs diverge and how sure the forecast is, since ramp takes months.
- **New product:** a few co-creation customers before any sales team.

| Signal | Action (house rule) |
|---|---|
| Under 3 sellers | No split; route by rule |
| Same customer retells story to 3 people | Name one owner first |
| Two boxes differ in product and process | Split by size |
| Same size, different buyers and proof by industry | Try one vertical |

## Mistakes to check for

- Headcount only. Five sellers in five segments.
- Different definitions per team.
- Splitting to fix a people problem.
- Mismatched hires after a fast split; refusing accounts as a way to keep scope.
- Promotion rules nobody can observe.

## Examples

Stripe split by growth and business model. Vercel sends high-traffic mid-size firms to enterprise handling. Plaid's leaders open Monday's meeting with what each learned from a customer, and its COO calls new hires directly.

## Output

1. Two-axis model with definitions. 2. Accounts placed. 3. Promote rules. 4. Win, penetration and reason table with n. 5. Organisation choice: stage, evidence for split, customer owner, transition risks. 6. Handoff list with queue time and one fix.

## Stop

- Do not use protected personal traits as attributes; check privacy rules for enriched data: verify.
- Team changes have employment effects: adviser. Draft only.

Related: `deciding-upmarket-move`, `planning-sales-capacity`.

## Sources

- [Jeanne DeWitt Grosser, Vercel COO (promotes Vercel)](https://www.youtube.com/watch?v=RmnWHz8HD74) - axes, few attributes, Stripe and Vercel examples
- [Jen Abel, founder-led sales](https://www.youtube.com/watch?v=969dwgu98qc) - caution on mid-market
- [Eric Sager, Plaid COO](https://review.firstround.com/executive-function-eric-sager-coo-plaid/) - organisation sequence, owner, rituals
