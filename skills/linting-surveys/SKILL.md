---
name: linting-surveys
description: Writes or checks a survey for bias, double questions, missing options and vague words, with a pilot plan. Use when a founder says "write a 7-question onboarding survey", "fix this biased survey" or "compare France with Sweden". Not for interview scripts, or for choosing what to build, see finding-underserved-outcomes.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Linting surveys

Prevents confident charts drawn from questions people could not answer honestly.

## Light path

For a pasted question, give the fault and one rewrite. Skip the rest.

## Ask

- The decision this survey changes, and who answers.
- Draft questions, answer options, languages, existing customer relationship.
- Is it anonymous? Any sensitive topic?

## Procedure

1. Name the decision. Delete questions that do not affect it.
2. Tell respondents the benefit to them, time needed, and that candour helps.
3. One defined concept per question.
4. Options: exclusive, exhaustive, precise, with "unsure" or "other".
5. Allow estimates ("about how many").
6. Replace agree/disagree with item-specific scales, and leading words with neutral ones.
7. One open question, at the end.
8. Remove irrelevant sensitive questions, or explain why and have them reviewed.
9. Apply the checklist in [references/calculation.md](references/calculation.md). It flags patterns; read each one.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
10. Pilot with an outsider thinking aloud. Fix, then launch.
11. Compare inside a country first, against that country's own baseline.

## Decision rules

- Item-specific scales are better about 95% of the time, per Stripe. Example: "How easy was setup?" rather than "I found setup easy: agree/disagree".
- Avoid "often", overlapping ranges and paired adjectives ("fast and easy").
- Would you ask this of a stranger on a bus? If not, rephrase (Stripe).
- **Are surveys useful?** Stripe promotes them, with response and completion more than tripled in its own case. Cagan limits them: they refine a known experience, and do not conceive a product. Condition: do you know the thing you are measuring?
- Surveys say what people report. Check against behaviour.

## Mistakes to check for

- "Help us" appeals that promise nothing. Jargon.
- Open text first. Ten questions when three decide.
- Treating a result as the product answer.
- Averaging across countries.

## International founders

Stripe's guide says people in France, Greece and India use extreme answers more, and Northern Europeans give fewer positives. Avoid ranking countries by raw scores; compare each to its own baseline (verify with your data).

## Output

1. Survey: question | type | options | decision it affects.
2. Lint report: item | issue | rewrite. Mark false alarms.
3. Pilot plan: five outsiders, questions to ask.
4. Analysis cautions, including who did not answer.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

The checklist reads English patterns and misses meaning; it is not proof of quality. Personal, health or employee surveys may carry privacy duties (not reviewed by a lawyer or CPA). Do not send.

## Sources

- [Stripe, survey design principles](https://stripe.com/guides/atlas/survey-design-principles): rules, scale and country differences.
- [Marty Cagan, market research limits (2006)](https://www.svpg.com/market-research-capabilities-and-limitations/): limits of surveys.
