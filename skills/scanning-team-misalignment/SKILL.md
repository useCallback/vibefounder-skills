---
name: scanning-team-misalignment
description: Reads permitted team records and lists possible conflicts between projects, such as duplicate work, clashing dates, unclear owners or missing people, each with evidence and a proposed conversation. Use when a founder says "what conflicts are forming between teams this week", "who must I talk to before shipping", "find duplicate work", or "set up a weekly misalignment scan". Not for judging staff performance, monitoring people, or resolving an executive conflict (aligning-leadership-team).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Scanning team misalignment

Teams discover clashes after the work is done. A weekly scan can surface them early, but it is often wrong, so its output is a reason to talk and never a verdict.

## Light path

Given two plans, list overlaps, date clashes and missing owners with a pointer to the line that shows each. Ask the founder to mark each true or false.

## Ask

- Current projects, priorities and owners, as stated by the founder.
- Records the scan may use: goals, documents, project channels, call notes. Which are off limits.
- Who will see the result.
- What was decided in person and is not in the records.

Do not request access to private messages, personal files or HR records.

## Procedure

1. Write the projects and priorities in the founder's words. This is the reference.
2. Confirm the permitted sources and that staff know the records are used this way.
3. Read them. Look for four things:
   - duplicate or overlapping work;
   - dates or promises that cannot all hold;
   - no owner, or two;
   - people affected who were never told.
4. For every item, cite the source and date. No citation, no item.
5. Separate **stated priority** from **observed attention** (what records mention). A mismatch is a question.
6. Rank by cost if left for two weeks, then by confidence (house rule).
7. Propose one conversation: who, what question, by when.
8. The founder marks each item **true**, **false** or **unknown**.
9. Track precision: true / (true + false). Also log misses the team found another way.
10. For larger work, hold a 30-minute cross-functional start meeting before building.

## Decision rules

- **Precision below half for three weeks:** narrow the sources or stop (house rule). The quality of this workflow was described as hit-or-miss by its user.
- **Unknown items** stay out of the precision figure and are reported as a count (house rule).
- **Absence from records is not evidence of neglect.** Ask about in-person decisions first.
- **Pre-ship check:** list who is affected, who was told, who agreed, who was not found.

| Signal | Safe wording for the conversation |
|---|---|
| Two teams, similar goal | "I see both of you working on X. Is it the same thing?" |
| Date clash | "Y needs Z by the 10th; Z's plan says the 20th. Which is right?" |
| No owner | "Who should we ask about this?" |
| Missing person | "Does support know about this change?" |

Tradeoff: open records give better context (Atlassian and AppLovin leaders favour this) but expose more. Choose the smallest set of sources that finds real conflicts.

Example: an enterprise lead at Anthropic reportedly used such a scan and found overlapping work before it was done. One account, by a company describing its own tools.

## Mistakes to check for

- Confident coaching about people from a few messages.
- Using the list in performance reviews.
- Counting messages as effort.
- Private material copied into a shared report.
- Old documents read as current plans.
- The same false alarm every week; add it to an ignore list with an end date.
- Items without dates or links.

## International founders

Worker-monitoring and works-council rules differ a lot by country. Ask counsel before any scan of staff communication, even when the tool allows it.

## Output

| Rank | Possible conflict | Evidence (source, date) | Teams | Confidence | Conversation and owner | True / false / unknown |
|---|---|---|---|---|---|---|

Footer: sources read, period, sources excluded, precision so far, misses logged.

Weekly message draft, at most five items, addressed to the founder only.

## Stop / limits

Stop if permission is unclear or if the request is about watching one person. Harassment, safety or legal claims go to the proper channel, not into this list. Draft only; contact nobody. Not reviewed by a lawyer or CPA. Related: `sampling-ground-truth`, `aligning-leadership-team`, `planning-okrs`.

## Sources

- [Anthropic's Head of Growth](https://www.youtube.com/watch?v=k-H4nsOTuxU), Amol: the scheduled scan and its limits.
- [Sherif, Atlassian](https://www.youtube.com/watch?v=hRtmV1mCBSE): open context, early cross-functional talk.
- [AppLovin CEO](https://www.youtube.com/watch?v=dlPCz8Jwypw): open records.

Auto-captioned videos by people describing their own companies; verify.
