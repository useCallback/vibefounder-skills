---
name: refounding-company
description: Helps a founder decide whether to rebuild an existing company around a new technology or direction, stay, or stop, with a cash-dip test, team plan and short experiments. Use when a founder says "we are stuck, should we rebuild around AI", "do we cut to the founders and rebuild", "plan a refounding", or "can we afford revenue falling while we rebuild". Not for a pre-launch idea pivot or for picking which staff to let go.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Refounding a company

A refounding makes numbers worse before better. Founders underestimate that dip, or read about the new technology instead of building with it.

## Light path

Ask three questions: Is the problem direction or speed? Has the founder personally built with the new technology? How many months can cash survive with falling revenue? If any answer is missing, that is the next step.

## Ask

- Revenue, costs, cash, and how dependent survival is on current customers.
- What the founder has built with the technology, and what it opened.
- Do you still want to work on this problem?
- Team, commitments to customers, contracts, board and investor rights.
- What has been tried, and for how long.

## Procedure

1. Separate **no direction** from **slow execution**. If it is speed, use `diagnosing-company-slowdown` and stop.
2. The founder builds with the technology until they can say which path it opens, in one paragraph and one demo.
3. Check desire. If the problem no longer matters to you, consider a new company and talk with investors and counsel.
4. Calculate base and worse cases with `references/calculation.md`. New revenue is zero on purpose.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Choose the form (table).
6. Budget the dip openly with the board. Keep financial plans conservative and product plans short.
7. Work by experiment, with design, product and engineering together.
8. Decide where to innovate: one or two places. Copy normal practice elsewhere, such as sales.
9. Talk with people who disagree; give a real choice and clear expectations. Parting follows fair process and counsel.
10. Review monthly: path visible, dip within plan, customers kept safe.

## Decision rules

| Condition | Form | Example |
|---|---|---|
| Little existing revenue, founders can build | Shrink to a core team and rebuild | Notion cut to two founders, moved to Kyoto, rebuilt for about 18 months |
| Survival depends on current revenue | Separate team or company inside | HubSpot's approach, per the host |
| Core model broken, cash strong | Stop most old work and rebuild | AppLovin after a 92% share fall |
| Technology not ready | Small experiments, wait | Notion's later agent effort failed for about 18 months before models improved |

- **Cash test:** cash must last rebuild months plus buffer. Not surviving in the base case means change the plan first. Use a buffer of at least six months (house rule).
- **Founder licence:** founders have more freedom to change things than hired CEOs (Zhao interview). It is not unlimited: contracts and board rights remain.
- **Former founders** on the team can loosen habits (Zhao).
- **Halving a mediocre organisation** leaves mediocrity, says AppLovin's CEO. Size alone is not the fix. Contested view.
- **Place:** a change of place helped Notion's morale. Moving abroad and renting out its San Francisco space made it cash-flow positive then.

| Verdict | When |
|---|---|
| Refound | Direction missing, path shown by own building, cash test passes, desire remains |
| Stay | Speed problem, or path not shown yet |
| Stop or start new | No desire, or cash test fails with no fix |

The verdict table is a house rule built from two founders' accounts; the trigger is partly a judgement.

## Mistakes to check for

- Reading about tools in place of building.
- Being far ahead of what the technology can do.
- Reinventing sales, pay and planning at the same time.
- Counting revenue from the new product in the dip.
- Leaving paying customers without notice or data export.
- Calling a disagreement "resistance" before listening.
- A refounding story told to staff before the board knows.

## International founders

Moving the team for a period can lower cost, as with Notion, but visas, tax residence and employment follow people. Get advice before the move.

## Output

1. Verdict and the one fact that would change it.
2. Dip table: month cash runs out, cash at the end of rebuild and buffer, base and worse case.
3. Path paragraph, demo evidence, first three experiments with dates.
4. Where we innovate / where we copy.
5. Customer protection plan.
6. People plan questions, drafts for board and team.

## Stop / limits

Not reviewed by a lawyer or CPA. Staff changes, investor rights, customer contracts and moving countries need counsel. Draft only. If cash fails, see `modeling-runway` and `planning-closure-or-layoff`.

## Sources

- [The Refounder](https://www.youtube.com/watch?v=ill76IbVuM8), Ivan Zhao, Notion: both rebuilds.
- [AppLovin CEO](https://www.youtube.com/watch?v=dlPCz8Jwypw): rebuild of the ad model, organisation views.

Self-reported, auto-captioned; verify numbers. Few cases, and both survived.
