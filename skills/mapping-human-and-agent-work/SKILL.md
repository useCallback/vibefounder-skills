---
name: mapping-human-and-agent-work
description: Produces a task and customer-outcome map with human owner, agent action, review, evaluation and hire decision. Use when a founder asks "which work should agents do", "should I hire or automate this", "create our agent org chart" or "split work between staff and AI". Not for setting up one agent (onboarding-ai-agents) or getting the team to use AI (driving-ai-adoption).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Mapping human and agent work

Prevents fast drafts with no shipped result, and removing people before exceptions and quality are handled.

## Light path

Pick one customer outcome. List five steps, risk, agent possibility, human owner and pass test. Pilot one low-risk step.

## Ask

- Customer outcome and current result.
- A week of manual tasks, hours, errors and exceptions.
- Data, access, legal and safety limits.
- People who do the work and what they want to learn.

## Procedure

1. Have staff log work. Do not record personal activity.
2. Group by customer outcome, time, variation and risk.
3. For each task try: agent alone in a safe test, person plus agent, normal process.
4. Choose agent teammate, a shared source-of-truth tool, or a personal agent.
5. Write pass threshold, test cases, owner, permissions, log and rollback.
6. Mark what a human approves, samples or always does.
7. Pilot on a limited set with a customer escalation route.
8. Measure correct results, review time, incidents and customer effect.
9. Expand only after the threshold. Re-test after model, data or workflow change.
10. Hire if the result is still undone, expertise is missing or human care is the product.

## Decision rules

- Every team must state human, AI and reviewed work (NFX).
- Track prototype to shipped and version 1 to version 2 time, not drafts or tokens (NFX).
- Automate what safely works before requesting resources. Investigate pass rate and review minutes before claiming saved time.
- Give juniors owned outcomes inside clear tests and senior support (NFX plus house rule).
- **Automated support:** NFX in Dec 2025 imagined 90% resolved by agents; NFX in Jul 2026 said firms that removed human support had to restore it. Branch: automate routine cases with easy human escalation; do not remove people only for cost.
- The three-person, $100M revenue company is an investor prediction, not a plan.
- Flex reported payment tracing from about 20 minutes to 15 seconds; a self-reported case.

## Mistakes to check

- Asking AI if its own work is good and stopping there.
- Average accuracy hiding harmful rare cases.
- No owner for agent output.
- Individually fast teams that do not ship.
- Cutting all juniors or learning work.
- Giving an agent more access than the test needs.

## International founders

Employment, privacy and automated-decision rules vary. Check before profiling people or moving personal data.

## Output

1. Map: outcome, step, owner, agent action, data, review, evaluation, failure, rollback.
2. Pilot and pass thresholds.
3. Net value: hours changed - review - correction - upkeep - error cost.
4. Keep, change, stop or hire decision with date.

## Limits

No autonomous hiring, firing, medical, legal, credit or safety decisions. Do not claim jobs can be removed from task time alone. Not reviewed by a lawyer or CPA. Next: see `onboarding-ai-agents`.

## Sources

- [Mission pod playbook (Gigi Levy-Weiss, NFX)](https://nfx.com/post/ai-first-company-structure-mission-pods); [1,000 Simultaneous Experiments (Levy-Weiss)](https://nfx.com/post/next-mental-state-for-founders): human and agent mapping
- [The 3-person unicorn startup (James Currier, NFX)](https://nfx.com/post/the-3-person-unicorn-startup): prediction only
- [The New Way To Build A Startup (Garry Tan, YC)](https://www.ycombinator.com/library/NH-the-new-way-to-build-a-startup); [Variance (Karine Mellata)](https://www.ycombinator.com/library/bo-this-startup-catches-fraud-at-scale); [Engineer 1 at Flex (YC blog)](https://www.ycombinator.com/blog/how-varsha-parthasarathy-became-engineer-1-at-flex-four-months-postpartum-chasing-a-problem-shed-lived/): approaches and self-reported cases
