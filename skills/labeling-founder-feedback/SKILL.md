---
name: labeling-founder-feedback
description: Produces a four-level label policy (FYI, suggestion, recommendation, plea), rewritten founder messages and a searchable log of strong requests. Use when a founder says "my team treats every remark as an order", "tag these comments by how strongly I mean them", "write a feedback-strength policy for Slack" or "people chase my random ideas". Not for personal performance feedback (exchanging-feedback).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Labeling founder feedback

Prevents people from spending weeks on a passing comment, or missing the one thing the founder truly cares about.

## Light path

Before sending, add one label and the reply you expect. If you would not fight for it, use FYI.

## Ask

- Recent founder comments that created work.
- How hard the founder would fight for each, and why.
- Who owns each decision.
- Any legal, safety, security or money instruction hidden as advice.

## Procedure

1. Collect ten comments and the work each triggered.
2. Give each one level.
3. Rewrite: label, request, reason, expected reply, decider.
4. Move true instructions out of the system. Call them decisions, with an owner and date.
5. Publish definitions. Let any leader use them.
6. Log recommendations and pleas: date, owner, reply, outcome.
7. Every quarter review: adopted, declined with reason, unanswered, right or wrong in hindsight.
8. If most messages are strong, reset.

## Decision rules

| Label | Meaning | Reply owed |
|---|---|---|
| FYI | Information | None, no action |
| Suggestion | I would consider it in your place | None |
| Recommendation | I studied it | May decline, must give the reason |
| Plea | Deeply considered, strongly wanted, still not a mandate | Decide and explain |

- Pleas are very rare: Shah says fewer than one hand.
- **Owner decides or founder decides:** HubSpot leaves the call with the responsible person; Chesky pulls decisions up and reviews work. Branch: autonomous owners versus one interdependent release. Say which mode applies.
- Declining with a reason must be safe. If the first decline is punished, the system is dead (house rule).
- Safety, law and security use an instruction, never a soft tag.

## Mistakes to check

- "IMO" as politeness that everyone reads as an order.
- Label inflation.
- Plea as a hidden command.
- Skipping the reason.
- Ranking people by how often they agree.

## Output

1. One-page policy with the table.
2. Original and rewritten messages.
3. Log columns: date, sender, owner, label, reason, reply, outcome, review.
4. Counts: label per sender, recommendations without reply, pleas per quarter.

## Limits

Use only messages the founder may share; remove personal data. Do not monitor staff. It does not replace decision rights: see `assigning-founder-roles`. Draft only.

## Sources

- [Zigging vs. zagging (Dharmesh Shah, HubSpot cofounder/CTO)](https://www.youtube.com/watch?v=dpw9Ue1HU48): labels, duties and HubSpot example (Dharmesh Shah). People spent months on things he had only mentioned.
