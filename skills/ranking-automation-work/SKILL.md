---
name: ranking-automation-work
description: Turns a resolved-ticket export into ranked operations to automate, with eval cases, permissions, error cost and a feedback loop. Use when a founder says "turn our support history into an agent spec", "rank what to automate" or "make evals from resolved tickets". Not for setting up human support, see running-support-loops, or grading agent quality, see building-ai-evals.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Ranking automation work

Prevents automating the most common request when the costly one is rarer but slow.

## Light path

Ask for ten categories with counts and minutes. Rank by minutes and name three to automate first.

## Ask

- Ticket export: category or text, count, handle minutes, outcome. Personal data removed.
- Systems an agent could touch, the user's own permissions, and the worst mistake.
- Who checks samples?

## Procedure

1. Export clean tickets. Remove names, addresses and secrets.
2. Group into distinct operations with a model and human sampling. Record how many were checked.
3. Rank the top 20 with [references/calculation.md](references/calculation.md). Columns: `operation,count,minutes,automatable` (0 to 1). It ranks minutes saved = count x minutes x automatable.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Build the top 20. Mark each share as measured or guessed.
5. Turn resolved tickets into tests with an expected result.
6. Give the agent the user's permissions, no more.
7. Label cost of error: low, high, severe. Show before and after for each change; ask extra confirmation when costly.
8. Load only the tools needed for the case.
9. Human takeover with the whole conversation.
10. Score production. Unmet requests go to an owner; failures become permanent tests.

## Decision rules

- Rank time, not count. Expect hundreds to low thousands of operations in a large history.
- Owner saw quality fall past about 200 tools. One company's observation.
- Old answers may have been wrong; sample before using them as truth.
- Owner reports hundreds of thousands of tickets, about 2,000 operations and 241 tools in 27 areas, with 829 changes in 25 weeks and usage up about 30% a week (self-reported by an investor and the company, Oct 2026, verify).
- Severe error with no undo: keep human approval even if the share is high (house rule).
- A large history will miss requests nobody filed; ask sales and users.

## Mistakes to check for

- One central AI team as a queue for everyone.
- Average minutes from a few long tickets.
- Agent rights broader than the user's.
- Personal data in test cases.
- Automating a thing that product should simply fix; see `triaging-feature-requests`.

## Output

1. Ranked table: operation | count | minutes | automatable | minutes saved | error cost.
2. Eval cases: ticket id | input | expected result | checked by.
3. Permission and risk table with confirmation rule.
4. Takeover design and feedback loop: unmet requests owner, failure-to-test rule.
5. Guess list with how to measure each.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not connect systems or grant access. Payments, medical, legal and identity actions need human approval and review (not reviewed by a lawyer or CPA). Draft only.

## Sources

- [Owner support queue, SaaStr feed (Jason Lemkin; investor in Owner; feed page, so the item may have moved)](https://www.saastr.com/feed/): the whole method; promotional, single company. The link is a feed; search it for Owner.
