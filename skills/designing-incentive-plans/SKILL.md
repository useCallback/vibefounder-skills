---
name: designing-incentive-plans
description: Produces an incentive plan sheet with behavior, metric, payout, gate, month-by-month scenarios and a gaming test for sales, customer success, PM or company bonuses. Use when a founder says "design our first AE commission plan", "should CSMs carry renewal quota", "give PMs outcome equity" or "stress-test our bonus". Not for base pay and equity bands (building-compensation-frameworks).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Designing incentive plans

Prevents paying for the wrong behaviour, or paying out cash the company has not received.

## Light path

Name one behaviour, one metric the person controls, one payout line, and three ways it could be gamed.

## Ask

- Role, goal and what the person controls.
- Full rep cost, gross margin, deal size, collection timing, refunds.
- Past results by rep; quota attainment.
- Contracts, wage rules and current plan.

## Procedure

1. Write the behaviour and the customer result.
2. Choose one main metric. Reject it if attribution is arguable.
3. Draft payout, start, timing, refunds and leaving rules for counsel.
4. Model poor, target and excellent years with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Choose year-to-date or monthly recovery of cost. A monthly reset pays more in uneven sales; the calculation shows it.
6. Compare paying on cash with paying on signature.
7. List failure modes: discounting, bad-fit deals, sandbagging, neglect of adoption, fighting over credit.
8. Add one gate or counter-metric per failure mode. If more than two are needed, simplify the plan.
9. Ask a rep to explain it back and compute one month. If they cannot, rewrite.

## Decision rules

- Sales (Graham citing Lemkin): rep first covers salary and benefits; then commission. If about 80%+ of reps hit goals, 20 to 22% rather than 10 to 11%. Pay more for upfront cash; pay on cash received. A pattern, not a standard.
- Lawful wages are never conditional on covering cost; only the variable part starts later.
- Customer success: base plus bonus on renewal rate, expansion or adoption. No explicit renewal quota unless there is a dedicated renewals team (Berner).
- PM: one business outcome per product, equity-heavy (Hogge, Divvy). **Disputed:** variable pay for PMs is unconventional. Use only when one product, one metric and delayed measurement are clear.
- Never reward output or AI token use (NFX).
- Burke: avoid complex bonuses; write the failure mode for each metric.

## Mistakes to check

- Heavy renewal weighting that crowds out adoption.
- Six variables.
- Changing terms after the work was done.
- Forgetting employer taxes in rep cost.
- Payouts that are profitable on revenue but not on gross margin.

## International founders

Commission, deduction, clawback and termination pay rules vary. Some places treat earned commission as wages. Verify before changes.

## Output

1. Plan sheet: behaviour, metric, data source, payout, gate, timing, owner.
2. Scenario table: collected, payout by month, total cost %, cash left.
3. Gaming table: failure, signal, response.
4. Plain explanation with one worked month, and counsel questions.

## Limits

Does not set legal wages or final contracts. The calculation excludes clawbacks, draws, caps and tax. Not reviewed by a lawyer or CPA.

## Sources

- [What early stage founders should know about comp (Kaitlyn Knopp and others)](https://review.firstround.com/what-early-stage-founders-should-know-about-comp-the-rules-to-break-and-a-few-you-should-actually-follow/): Molly Graham, Stephanie Berner, Tyler Hogge formulas
- [Mission pod playbook (Gigi Levy-Weiss, NFX)](https://nfx.com/post/ai-first-company-structure-mission-pods): avoid usage metrics
- [The most politically dangerous role (Katie Burke, COO Harvey)](https://review.firstround.com/the-most-politically-dangerous-role-in-the-c-suite-katie-burke-coo-harvey/): simplicity and gaming
