---
name: sampling-ground-truth
description: Reviews raw support cases, calls, orders and staff comments against polished reports, finds patterns behind single complaints, and compares defect rates by category. Use when a founder says "tell me what customers say that our dashboard hides", "go through yesterday's worst orders", "what does this complaint mean", "set up a daily ops review", or "find contradictions in support and sales calls". Not for user interviews about new ideas or for chat-based team conflicts (scanning-team-misalignment).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Sampling ground truth

Reports become smoother at each level. One vivid complaint can also mislead. This skill goes from raw case, to pattern, to system fix.

## Light path

Read ten raw items. Return three quotes or facts, what they may mean, how to check frequency, and one question to the owner.

## Ask

- Sources the founder is permitted to read: support, call transcripts, feedback, orders, survey comments.
- The polished report for the same period.
- Counts by category, if available.
- Who owns each area.

Do not turn an unclear comment into a quote. Remove personal data not needed.

## Procedure

**Weekly signal review**

1. Draw a sample. Random for the general picture, plus the best and worst cases. Keep the two apart.
2. Write two columns: **what was said or happened** and **interpretation**.
3. Compare with the report. List the contradictions.
4. Reply to owners with a short **question**, not an order.
5. Ask for frequency, evidence and fix. Recheck on a date.

**Daily anomaly review**

6. Look at daily numbers per market or segment; sort worst and best.
7. Open the raw case. Watch one order live or redo it yourself.
8. Write a hypothesis. Query whether similar cases share the defect.
9. Compare rates with `references/calculation.md` (category, orders, defects). Read the interval and the thin flag.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
10. If general, fix the system. If a great case, copy it elsewhere. If neither, log it and stop.

**Yearly reset**

11. Ask what you would do if today were day one, and forbid defence of current plans. Put customers who left in front of the leaders.

## Decision rules

- **A detail must be generalised before it matters** (Payne). One case starts a query, not a policy.
- **Obvious fixes** need no A/B test (Payne).
- **Sample; do not read everything.** Pomel (Datadog) samples, though he still reads every staff survey comment.
- **CEO product input is non-blocking** (Pomel). A question must not become an approval step.
- **If the CEO cannot understand a feature,** ask whether customers can (Pomel).
- **Small counts:** under 30 orders or 5 defects, call it a lead to check (house rule).
- **Overlapping intervals:** do not claim a difference (house rule). Testing many categories will produce some false alarms.
- **New CEO:** can usually observe three to six months; Arora says he saw over 300 startups in six.

| Found | Next step |
|---|---|
| Same defect in many categories | Look for a shared cause |
| One category high, interval clear of the rest | Open ten cases there |
| One event explains it (a marathon broke Boston routing) | Note the event, add a check |
| Worst-profit orders look odd | Consider fraud; involve the right specialist |

Example: a missing ciabatta led DoorDash to find about 35% higher defects in categories spread over several aisles, and then to store maps.

Agents can help read usage for friction (Artemis). Give them the same rule: cite the case, separate fact from guess.

## Mistakes to check for

- Monthly averages.
- The loudest case treated as the typical one.
- Leaders staying at altitude, or diving in and giving orders.
- Retaliation, or staff fearing it. Ask about systems.
- Anonymous comments traced to people.
- Comparing a category with a total that includes it. The calculation uses all the **others**.

## International founders

Call recording, staff monitoring and survey anonymity rules differ by country. Confirm permission before reading transcripts.

## Output

| Item | What happened | Interpretation | Report says | Contradiction? | Question to owner |
|---|---|---|---|---|---|

Then: pattern table (rate, others, interval, thin?), fixes with owner and recheck date, unresolved list, and number of items sampled out of how many.

## Stop / limits

Safety incidents, fraud and personal-data leaks go to the responsible specialist at once. Draft questions only; do not contact customers or staff. Privacy questions: not reviewed by a lawyer or CPA.

## Sources

- [Christopher Payne](https://review.firstround.com/scaling-doordash-to-market-dominance-christopher-payne-former-coo-doordash/), ex-DoorDash COO: anomaly routine and cases.
- [Olivier Pomel](https://www.ycombinator.com/library/au-what-top-ai-labs-are-really-doing-with-observability), Datadog: random sampling by questions.
- [Broccoli founders](https://www.ycombinator.com/library/hg-building-ai-for-the-650b-home-services-market): monitored every early call.
- [Artemis](https://review.firstround.com/inside-artemis-ai-vs-ai-war-shachar-hirshberg-dan-shiebler-co-founders-artemis/): agents reading usage.
- [Sasan Goodarzi](https://www.youtube.com/watch?v=uQaipciNW5o), Intuit: day-one question. [Nikesh Arora](https://www.youtube.com/watch?v=yco9JP0PyLM): observation period. Auto-captions; verify.
