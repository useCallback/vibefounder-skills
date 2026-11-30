---
name: running-culture-surveys
description: Produces a short employee survey, privacy-safe eNPS and 12-month stay results, a triaged culture bug list, an all-hands reply and a versioned culture document. Use when a founder says "run a culture survey", "which complaints matter", "our old norm no longer works, fix or keep", "which question predicts attrition" or "reply to culture criticism". Not for manager scoring during fast growth (auditing-culture-during-growth).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Running culture surveys

Prevents asking without acting, reacting to the loudest comment, and exposing people in small groups.

## Light path

Ask two questions (recommend 0 to 10; here in 12 months) and one free text. Fix one thing, decline one with a reason, report both.

## Ask

- Headcount, segments of at least five, languages, past survey.
- What is open to change and what is not.
- Privacy promise, tool, who sees raw data, local rules.

## Procedure

1. Before the survey, state what will be published and what is redacted. Keep that promise.
2. Ask: likelihood to recommend working here and why; likely to be here in 12 months; what blocks your work.
3. If the answer is "the people", ask which behaviours.
4. Remove names. Score with `references/calculation.md`; hide groups under five and block subtraction as it says.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Cluster comments: blocks the work, conflicts with values, preference. Route health, accommodation, harassment, pay or retaliation to the right process first.
6. Decide each issue: fix with date, works as designed with reason, not now.
7. Report scores, decisions and owners at all-hands.
8. Update the culture document. Describe what exists; mark aspirations. Give it a version.
9. Separate company rules from team rules.
10. Repeat quarterly. Track closure and, yearly, whether answers predicted exits.

## Decision rules

- eNPS = % scoring 9 to 10 minus % scoring 0 to 6.
- **Which question:** Shah (HubSpot) ran the loop on recommendation score; Burke, also from HubSpot, found 12-month intent was the only predictive item and eNPS was not. Branch: use eNPS for the conversation and stay intent as a local leading indicator, after checking it on your own cohorts.
- Shah: culture should change with scale; a few core values stay. Keep a value through inconvenience; change the expression when it becomes a bug.
- Local exceptions follow the work, such as support hours.
- About 20% unhappy at any time (Burke, anecdote). A ratio of complaining to fixing matters more than one complaint; one frequent critic was right about 75% of the time.
- **Publish comments or not:** HubSpot published all; house rule, redact harassment, identity and small groups first.
- HubSpot dropped its no-titles rule at hundreds of staff because titles have outside value.

## Mistakes to check

- Announcing a "culture project" cold; Shah's email drew one of his worst reactions.
- Aspirations written as facts; a frozen deck.
- Dismissing everything as preference.
- Retaliation or guessing who wrote a comment.
- Comparing different segment sets over time.

## International founders

Employee privacy, works council and cross-border data rules may apply. Ask local counsel before collection.

## Output

1. Survey and privacy notice draft.
2. Score table with hidden groups.
3. Bug list: issue, evidence, class, decision, owner, date, reply.
4. All-hands note and culture document changes.
5. Prediction check: answer versus later voluntary exits, in safe cohorts.

## Limits

No individual risk scores. Stop and escalate safety, harassment or threats. Not reviewed by a lawyer or CPA.

## Sources

- [Zigging vs. zagging (Dharmesh Shah, HubSpot cofounder/CTO)](https://www.youtube.com/watch?v=dpw9Ue1HU48): survey, bugs, versions, titles
- [The most politically dangerous role (Katie Burke, COO Harvey)](https://review.firstround.com/the-most-politically-dangerous-role-in-the-c-suite-katie-burke-coo-harvey/): prediction, triage, transparency
- [What Makes a Great Founder (Ben Horowitz; host Brian Halligan, HubSpot cofounder)](https://www.youtube.com/watch?v=dFT4xj57D7U); [How to Start a Cultural Revolution (Ben Horowitz, a16z)](https://www.youtube.com/watch?v=YVVick2kf8c): behaviours, perks are not culture
