---
name: testing-voice-agents
description: Builds a QA plan for a phone agent with a scenario matrix, three-layer scorecard, guardrails and rollout. Use when a founder says "write a QA plan for our phone agent", "what do we simulate before 10,000 calls?" or "plan A/B tests for sales calls". Not for text agents, see building-ai-evals, or live pilots, see piloting-ai-services.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Testing voice agents

Prevents ten good test calls being treated as proof for thousands, and an agent that promises an order it never places.

## Light path

Give ten scenarios, three scores each and one rule: an order counts only when the system shows it.

## Ask

- Call flows, policies, product rules, real call samples with consent.
- Outcome wanted, tools the agent can use, payment steps.
- Who calls: language, age, noise, speed.

## Procedure

1. Import existing call flows, policies and product rules.
2. Score three layers: outcome reached; right steps and tool calls; audio (latency, interruptions, noise).
3. Build the matrix: usual calls; restarts; all details given at once; slow and fast talkers; addresses; policy changes; vocal trouble such as screaming, whispering or a voice switch.
4. Add rare critical cases by hand. Do not trust averages.
5. Guardrails: payments; confirm the order exists before saying it does; a path to a person.
6. Simulate in volume, then pilot with a small group.
7. Monitor live calls; A/B wording and track the effect on sales and complaints.
8. Compare with human results for the same hours.
9. Rerun on each model, voice or policy change.

## Decision rules

- Ten test calls cannot support millions (Hopkins). Ten six-minute calls take an hour, so automate simulation.
- Intent and final step matter more than word error rate.
- 1% errors are serious when orders are taken with no person.
- Simple AI targets under 600 ms response (verify). Tune end-of-turn detection to your callers.
- **Spend on quality or cost?** Sales agents can spend more because revenue rises; support vendors compete on cost. Condition: does better quality change your income?
- Simple AI varies voice and accent by caller. This pack does not recommend that without legal and ethical review (house rule).
- Simple AI claims 30% better upsell than trained reps and Omaha Steaks expands staff 15x from October; self-reported.
- A/B wording must be true. Discounts and savings claims need evidence.

## Mistakes to check for

- Over-weighting transcription.
- Testing only what human agents get wrong.
- Promised order never placed.
- Averages hiding a group of callers it fails, such as older people or strong accents.
- No disclosure plan.

## Output

1. Scenario matrix: scenario | caller variation | expected tool calls | pass rule.
2. Scorecard: outcome | steps | audio, with latency at p50 and p95 (half and 95% of calls are at or below).
3. Guardrail list and human handover rule.
4. Rollout stages and stop triggers the founder sets.
5. A/B plan: one wording change, measure, minimum run, complaint watch.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Recording, robocall and AI disclosure laws vary by country and US state; refer to counsel (not reviewed by a lawyer or CPA). Do not place calls. Draft only.

## Sources

- [Hopkins, Coval (YC)](https://www.ycombinator.com/library/ba-what-it-actually-takes-to-deploy-a-voice-agent-to-a-fortune-500): scorecard and market.
- [Simple AI founders (YC)](https://www.ycombinator.com/library/bv-this-ai-startup-is-taking-over-phone-sales): production lessons and claims.
