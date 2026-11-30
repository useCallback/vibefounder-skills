---
name: automating-growth-experiments
description: Designs a four-stage AI loop for small conversion tests with approval tiers, brand and trust rules, a weekly scorecard and a widening rule. Use when a founder says "build an agent loop for small conversion tests", "which tests may run without us", "let AI run our A/B tests" or "should we run this controversial test". Not for choosing which growth work matters (reviewing-growth-roadmaps).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Automating growth experiments

An agent can produce tests faster than anyone can judge them, and squeeze a metric until trust is gone. Start with the safest changes and widen only on evidence.

Evidence is early: the main case is an internal effort at Anthropic, a few months old when described, covering copy and small interface changes, with no result size given.

## Light path

"May this one test run without us?" Use the tier table. Give the tier, the reason and the guard metric. Stop.

## Ask

- Weekly visitors and conversions on the pages considered.
- Past tests and results, with losses.
- Brand rules, legal limits, banned claims.
- Who approves, and how many minutes a week they have.
- Tools the agent may touch, and how a change is undone.

## Gate

Compute the test length with reviewing-growth-roadmaps. If no test on these pages can finish in about a month, do not build the loop. Use people and judgement.

## Procedure

1. **Idea.** The agent proposes from past data. Each idea: page, problem, change, metric, guard, expected lift, why.
2. **Build.** It makes the variant behind a flag, with a one-step undo.
3. **Check.** A separate check reads the variant for brand, truth, accessibility, languages, broken states. Never the same prompt that wrote it.
4. **Approve and ship.** By tier. A person owns every live test.
5. **Analyse.** Fixed sample and end date, set before launch. Store the result, including losses, where the next idea step reads it.
6. Score each stage weekly. Find the stage that fails most.
7. Begin with copy and minor interface only.
8. Widen one tier when results rise and review time falls for four weeks in a row (the four weeks are a house rule).
9. Narrow at once after any harm.

## Approval tiers (house rule)

| Tier | Change | Approval |
|---|---|---|
| 0 | spelling, layout bug | after the fact |
| 1 | copy and small interface on low-risk pages | sampled before launch |
| 2 | onboarding steps, emails, defaults | every one, by owner |
| 3 | price, terms, consent, cancellation, claims, children, health, money | not automated |

## Trust rules

- Never run a test you would refuse to ship. If it wins, you must ship it.
- Merely uncomfortable: run only with conviction and a larger expected return.
- Leave money on the table to protect trust.
- No hidden costs, fake scarcity, trick wording, harder cancellation, or pretending to be a person.
- Users must not be harmed in either arm.

## Decision rules

- For products whose core value is AI, move from 60-70% small bets toward 50/50 or 70% large. Others should not copy that split. (Head of growth, Anthropic.)
- **Do many small tests help?** Brian Chesky warns that disconnected tests break a product into pieces. The loop suits isolated small changes. Condition: the change does not cross a user's journey. If it does, a person designs it.
- Net value = sum of (measured win × affected revenue) − review cost − reserve for harm. Use confirmed wins only.
- A junior-like win rate is not senior judgement. Do not let the loop choose strategy or handle stakeholder work early.
- Repeat a surprising win before celebrating. With many tests, some winners are chance.

## Weekly scorecard

| Stage | Measure | This week | Last 4 |
|---|---|---|---|
| Idea | accepted ÷ proposed | | |
| Build | passed first check ÷ built | | |
| Check | problems found after launch | | |
| Ship | review minutes per test | | |
| Analyse | confirmed wins ÷ finished | | |
| Harm | complaints, refunds, guard breaches | | |

## Mistakes to check for

- Too little traffic, so noise is shipped.
- The agent choosing its own success metric after seeing data.
- Overlapping tests on the same users.
- Losing tests never recorded.
- Variants in languages nobody on the team reads.
- An agent with permission to change prices or send mail.

## International

Test rules, consent for experiments and cookies differ by country. Native readers check each language.

## Output

1. Loop diagram in words: stage, tool, input, output, owner.
2. Tier table adapted to your pages.
3. Trust rules, signed by a named founder.
4. Scorecard with baselines.
5. First five tests, with sample and end date.
6. Undo steps and a stop rule.

## Stop

Do not connect or launch anything. If no one can review weekly, do not run the loop. Consent and consumer-protection questions: not reviewed by a lawyer.

## Sources

- [Anthropic automating its own growth](https://www.youtube.com/watch?v=k-H4nsOTuxU), Amol, head of growth: loop, split, trust rules.
- [Chesky's playbook](https://www.youtube.com/watch?v=4ef0juAMqoE), Brian Chesky, Airbnb: warning.
- Tiers, scorecard and widening period are house rules.
