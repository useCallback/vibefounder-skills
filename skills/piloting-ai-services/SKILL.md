---
name: piloting-ai-services
description: Plans a narrow AI pilot next to an existing human service, with baseline, full review, expansion and rollback rules. Use when a founder says "plan a two-hour AI call pilot", "when can the customer cancel the outsourced team?" or "what should be automated versus reviewed?". Not for building the test set, see building-ai-evals, or pre-launch voice checks, see testing-voice-agents.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Piloting AI services

Prevents cancelling the human fallback after one good evening.

## Light path

Define one narrow time window, one measure against the human result, and who reads every interaction.

## Ask

- Current service, cost, error and best result for the same hours. Blank if unknown.
- Scripts, procedures, systems, worst possible mistake.
- Who reviews, who can stop it, what the customer was told.

## Procedure

1. Document scripts and standard procedures. Connect systems. If there is no API, an agent may use the human interface with limited permissions.
2. Measure the baseline: same hours, cost, outcomes, errors.
3. Choose narrow hours, such as 5-7 pm.
4. Tell users when they are speaking to an AI, where law or your policy requires; default to telling (house rule).
5. Review every interaction in the pilot.
6. Fix overnight.
7. Expand: evening, weekend, live. Each step needs the previous gate met.
8. Keep human review for hard cases, with a screen that shows the evidence.
9. Compare with the baseline. Report counts.
10. Keep the fallback until the customer and founder agree the exit test is met.

## Decision rules

- Review agents need policy, tools, and internal plus external data (Variance). Variance claims about 99% triaged; vendor number, verify.
- Validate AI ranking against a human ranking with quoted evidence (Alex).
- Broccoli went live in two weeks, 5-7 pm: three bookings against a previous overnight best of two; then 19 in a weekend against five. Tiny samples, one vendor.
- **Cancel now?** One customer wanted to cancel after one evening; the founders said too soon. House rule: keep the fallback through at least one unusual week.
- **Full automation or a human layer?** Route by risk: easy and reversible automatic, costly to a person.

## Mistakes to check for

- Cancelling the fallback early.
- A decision with no screen to inspect it.
- Prompt injection or users gaming the agent; test it before live use.
- Generalising from a small sample.
- Comparing AI hours with different human hours.

## International founders

Business registries and identity rules differ by country. Verify before reusing a check.

## Output

1. Baseline table: measure | human | source | hours.
2. Pilot plan: window, gate, reviewers, duration.
3. Monitoring sheet: case | outcome | error type | severity | review minutes.
4. Expansion and rollback triggers with numbers the founder sets.
5. Hard-case routing list and customer note draft.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not go live, contact customers or cancel suppliers. Employment effects and recording consent need counsel (not reviewed by a lawyer or CPA).

## Sources

- [Broccoli founders (YC)](https://www.ycombinator.com/library/hg-building-ai-for-the-650b-home-services-market): pilot steps and numbers. [Karine Mellata, Variance (YC)](https://www.ycombinator.com/library/bo-this-startup-catches-fraud-at-scale): review building blocks.
- [Alex founders (YC)](https://www.ycombinator.com/library/d4-alex-your-ai-recruiting-partner): validation. [NFX on AI-first structure](https://nfx.com/post/ai-first-company-structure-mission-pods): human layer.
