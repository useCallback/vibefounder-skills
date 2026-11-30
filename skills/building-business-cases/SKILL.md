---
name: building-business-cases
description: Builds a range-based ROI sheet, proof plan and proposal with a small and a full option that a champion can take to finance. Use when a founder says help my champion get CFO approval, build the ROI, make a proposal with options, there is no budget for this, why now. Not for investor models or for setting your general price.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Building business cases

If you leave the numbers to the customer, the deal waits for a spreadsheet nobody writes. If you invent them, finance stops believing you.

## Light path

Give a one-page case: goal, cost today, conservative and aggressive benefit, price, and the first assumption finance should test.

## Ask

- Customer's stated objective and funded initiatives; who approves; what evaluators must clear.
- Baseline numbers and where each came from. Measured test results. Price today and at full rollout.
- Missing figure: leave a labelled blank, with the question to ask.

## Procedure

1. Chain it: product ability, initiative it helps, company objective.
2. Describe as-is and to-be in the customer's words.
3. Quantify during the technical test, not after winning it.
4. Separate hard savings (money leaves the budget) from soft (time, risk).
5. Compute conservative and aggressive: benefit = units x change x value per unit. Show all inputs.
6. Subtract costs on their side: setup, training, migration, staff.
7. Show net yearly benefit, ratio to price, payback months = total first cost / monthly net benefit.
8. Cost of delay = conservative monthly net benefit x months of waiting. Skip it if benefit is mostly soft.
9. Agree each number with the customer and write who agreed and when.
10. Price two options: today's start, and the full estate. Show unit price at scale.
11. Answer: why do anything, why you, why now.
12. Make three views: executive, manager, user.

Checkpoint: recompute with the largest assumption halved. If the case fails, say so.

## Decision rules

- **No budget line** is normal in a new category: attach to a funded initiative (a16z enterprise panel).
- **Timing:** gather ROI in the middle of the process (Cranney).
- **Which number for whom:** executives prefer the upside; evaluators prefer the number that clears the internal hurdle (Cranney). Show both, from the same inputs.
- **Range, never a single point,** and numbers agreed with the customer (Cranney).
- **Hard savings alone should cover the price** before soft ones are added; if not, present it as a strategic bet (house rule).
- **Proof:** one test result at the customer is worth more than a vendor average (house rule).

## Mistakes to check for

- Unpriced scale: the buyer fears the bill after success.
- The customer left to write the ROI.
- Counting the same hour twice as time and headcount.
- Saved minutes turned into salaries with no plan for that time.
- Leading with the solution rather than the objective.
- Copying another customer's result as this one's.

## Example

A Google case study for Yubico cited no successful phishing, 90% fewer support contacts and sign-in four times faster than a phone app. One customer's report, dated: verify before use.

## Output

1. One-page summary for the approver.
2. Table: driver, baseline, source, low, high, hard or soft, agreed by, date.
3. Net benefit, ratio, payback, cost of delay, halved-assumption result.
4. Proof plan: what test will settle which number.
5. Proposal: start option, full option, scope, not included.
6. Three short views and the forwardable note for the champion.

## Stop

- Present estimates as estimates. Do not promise savings or tax effects.
- Contract guarantees go to counsel; accounting treatment to the buyer's finance team.
- Draft only. Remove confidential customer data before reusing the sheet.

Related: `designing-pilots` for the test, `planning-enterprise-close` for the path to signature.

## Sources

- [Mark Cranney, a16z Field Sales Boot Camp](https://a16z.com/go-to-market-boot-camp-for-startups-field-sales/) - chain, timing, hard and soft, options
- [Tom Blomfield, YC](https://www.ycombinator.com/library/Mo-the-sales-playbook-for-founders) - value equation with customer
- [a16z enterprise startup advice (Yubico, CrowdStrike, Ma, Parrish and others)](https://a16z.com/enterprise-startups-advice-on-hiring-firing-scaling-and-selling/) - no budget for new categories, Yubico case
