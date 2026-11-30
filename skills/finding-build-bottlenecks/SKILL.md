---
name: finding-build-bottlenecks
description: Maps the path from customer pain to shipped fix, totals waiting time per stage and names the single bottleneck. Use when a founder says "we code fast with AI but ship slowly", "where is it stuck?" or "design the agents for our product loop". Not for choosing features, see running-product-cycles, or incident debugging.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Finding build bottlenecks

Prevents speeding up coding, the fastest stage, while work waits in defining, review or testing.

## Light path

Ask for the last three shipped fixes and their dates. Name the longest wait and one action.

## Ask

- Dates for pain reported, identified, defined, built, reviewed, tested, released, improved. Blanks stay blank.
- Which parts use agents, and what they can access.
- Which changes are high-risk (money, data, security)?

## Procedure

1. Start the clock at customer pain; stop at a shipped fix.
2. Collect 5-10 recent items (house rule). Include one that failed.
3. Total the waits with [references/calculation.md](references/calculation.md). Columns: `item`, then stage dates in order (YYYY-MM-DD), for example `item,pain,identified,defined,built,reviewed,released`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Read the ranked stage totals. Attack only the longest.
5. Ask why it waits: no information, no person, no rule, or poor code structure.
6. Connect an agent to traceable sources so each insight links back to the customer.
7. Hand over one contract: evidence of the problem, requirements an agent can use, a working prototype.
8. Route low-risk reviews automatically, high-risk to a person. Write which is which first.
9. Make documents readable to agents.
10. Re-time. Expect a new bottleneck.

## Decision rules

- Traceable insight tells you whom to call; it does not replace calls (Charles).
- Reserve people for large bets. Good code structure is a precondition.
- A small team picks one dimension to be best at (Charles).
- **Summaries or presence?** Charles uses agents to triage feedback. Deng says summaries cannot carry empathy; Cagan says reports get ignored and people should be in the room. Condition: triage and scale, or understanding.
- Ramp's published numbers are self-reported and promotional: 75% of pull requests from its agent, 93% handled by a review agent, 60% of flagged interface issues fixed in 24 hours. Do not use as a target.
- If more than one stage ties, fix the earliest (house rule).

## Mistakes to check for

- Feeding raw complaints to an agent with no source.
- Asking an unconnected chatbot what to build.
- A prototype with no evidence of the problem.
- Average time hiding one item stuck for weeks; check the maximum.

## Output

1. Stage table: stage | total days | median | longest item | share.
2. Bottleneck in one sentence, with evidence.
3. Next rule or agent: input, output, what it may not do, human gate.
4. Risk routing table.
5. Re-time date and expected change.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not give agents new permissions; propose them. Security, payment and personal-data changes need a person. Draft only.

## Sources

- [Geoff Charles, Ramp](https://www.youtube.com/watch?v=ZG8Mf3P9xzI): stages and Ramp claims.
- [Peter Deng](https://www.youtube.com/watch?v=8TpakBfsmcQ) and [Marty Cagan, The nature of product](https://www.youtube.com/watch?v=h-KVGHoQ_98): presence over summaries.
