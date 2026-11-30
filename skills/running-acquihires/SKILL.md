---
name: running-acquihires
description: Prepares an acquihire (buying a company mainly for its team), with diligence list, deal math, retention and 90-day plan, using a step-by-step calculation. Use when a founder asks "should we acquihire this team", "what do we check", "model price, retention and note payoff", or "we are the team being acquihired". Not for product acquisitions or legal, tax or immigration advice.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Running acquihires

A team deal fails when the team has already left, when hidden debts follow, or when nobody planned day one. The sample math and checks make these visible.

## Light path

Price = people who accept × price each, up to a cap. Subtract debts and wind-down cost. The rest goes to shareholders. Work `references/calculation.md` once and stop.

## Ask

- Need: roles, date, and which of your people will manage them.
- Target team list, active or leaving, pay, visa, location.
- Debts, taxes owed, personal guarantees, shareholders' vetoes, IP owners, disputes.
- Who supplied the deal and why now.

## Procedure

1. Define need, deal team, decision owners.
2. Map the ecosystem. Why did this deal appear?
3. Verify who is active, goals, skills. Assess each person; founder praise does not replace it.
4. Diligence: cash, debt, guarantees, unpaid taxes or wages, blocking holders, IP, contracts, disputes.
5. Separate employment value (pay, level) from deal value.
6. Collect the inputs in `references/calculation.md` and work its steps.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
7. With counsel choose IP purchase or licence plus release of claims. Avoid a merger or stock purchase, since liabilities may come along (a16z).
8. Condition closing on named acceptances where key. The calculation's `minimum_accepted` models it.
9. Set levels by current staff. Prepare managers.
10. Day 1, 30, 60, 90 plan; first review within 30 days of close; post-mortem.

Checkpoint: no price talk before people have met (house rule; a16z calls early price talk a yellow flag).

## Decision rules

- Match pay to equivalent current staff (a16z). Deferring part of the price to retention protects value but complicates a simple deal.
- Minimum: a defensive IP licence and release of claims (a16z).
- Consider all key people accepting as a closing condition.
- Culture conflict is the risk a16z ranks first.
- Illustration only: ten engineers at $200K capped at $2M; $100K note plus $50K wind-down; balance to holders; $1M retention over four years. The $150,000 is debts, not the price.

## Mistakes to check for

- A "virtual" team already dispersing.
- Two policy sets after closing.
- Investors' preference ignored. If holders have preferred stock, use `explaining-term-sheets`.
- Hidden vetoes.
- Promised visas or relocation not confirmed.
- Managers told on day one.

## International founders

Employment transfer, visas and tax are local. The source is US-centric, 2022. Use local counsel per worker location.

## Output

Fit decision, data-room request list, blocker list, calculation table (accepted low/base/high), structure comparison for counsel, retention plan, 90-day plan.

## Stop and limits

Not reviewed by a lawyer or CPA. Employment, immigration, tax, IP and transfer rules go to counsel. Do not contact their staff without the founders' agreement. No offers by the agent.

## Sources

- [The Complete Guide to Acquihires](https://a16z.com/the-complete-guide-to-acquihires/), Blackwood and Ferguson, a16z 2022: whole process and example
