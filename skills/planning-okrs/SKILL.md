---
name: planning-okrs
description: Plans an annual or quarterly cycle and checks OKRs (objectives with measurable key results) for owners, dates, shared-resource overload and shared understanding. Use when a founder says "plan our annual offsite", "check our OKRs for gaps", "red-team this plan", "do we need OKRs yet", or "does the team know our goals". Not for cutting a priority list or choosing metrics (cutting-priorities) or setting one ambitious number (setting-stretch-goals).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Planning OKRs

People leave planning meetings agreeing on words, not on outcomes. Hidden shared resources then break the plan. The final check here is whether people can state the plan back.

## Light path

For a small team: one to three goals, each with one observable result, one owner and one date. Ask everyone to write the goals from memory next week. That is enough.

## Ask

- Team size, stage, and how often goals change today.
- Last period's goals and honest results.
- Draft objectives and who needs whose help.
- Period start and end dates; board inputs.

Do not create key results from slogans. Ask what "done" looks like.

## Procedure

1. Two to three weeks before: purpose, agenda, team survey, board and team inputs.
2. Review last year and the role gaps.
3. Choose three to five three-year objectives, then three to five one-year outcomes.
4. Leaders share priorities together; settle dependencies in the room.
5. Write 90-day OKRs: observable result, owner, date, helpers.
6. Check the plan with `references/calculation.md`. Fix missing owners and dates. Discuss each overloaded helper by name.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
7. Give drafts to teams: what is missing, are the dates real, what help is needed?
8. Red-team: for each objective, ask what would make it fail and who would see it first. Log answers.
9. Publish all plans.
10. Quiz: ask people separately for the goals, in order, their own part and their needs. Score the answers with `references/calculation.md`; gaps show where the message failed.

## Decision rules

- Each key result must answer what done looks like (Martin).
- Link 90- or 180-day OKRs to the one-year plan. Do not cascade them mechanically down every level (Martin).
- Metrics show whether the work paid off; OKRs build new ability (Martin).
- **Overload:** the check flags a helper needed by three or more key results. Three is a house rule; change the limit to fit.
- **Alignment test:** Altman's version asks ten random people for the top three goals and compares. He says founders always expect agreement and no two people match. Match paraphrases by hand before scoring.

| Situation | Choice |
|---|---|
| Goals change weekly, fewer than about 10 people | One to three written goals and a weekly number (Altman's preference) |
| Early, but the team values the ritual | EvolutionIQ used OKRs from three people although goals moved weekly; staff complained when they were paused |
| Several teams share people | Full cycle with dependency check |
| One connected product | Consider `running-one-roadmap` in place of team OKRs |

These are compatible: few goals, always written.

Example dependency: sales wants enterprise customers, so product security and a different onboarding flow become part of the sales goal.

## Mistakes to check for

- Goals set by each function alone.
- A thousand dictated OKRs, or strategy so abstract that nobody can act (Parikh).
- Tasks listed as results.
- Two owners.
- Dates copied to the last day of the quarter.
- Stretch goals and commitments mixed without labels (see `setting-stretch-goals`).
- Planning that takes a month. Airbnb limits its budgeting to a week or two (Chesky; one company).

## Output

1. Offsite agenda with pre-work dates.
2. Three-year, one-year, 90-day plan on one page.

| Objective | Key result (done means) | Owner | Date | Helpers | Top failure risk |
|---|---|---|---|---|---|

3. Overload list and decisions taken.
4. Red-team log.
5. Alignment score: same order, same goals, with the date of the repeat.

## Stop / limits

Draft only; do not publish to staff. Linking OKRs to pay or dismissal needs employment advice; not reviewed by a lawyer or CPA. The main source sells planning services, so treat its process as one method.

## Sources

- [Annual Planning That Drives Execution](https://www.techstars.com/blog/founder-advice/annual-planning-that-drives-execution-a-practical-guide-for-founders) and [Building Aligned OKRs](https://www.techstars.com/blog/founder-advice/building-aligned-okrs-that-drive-team-execution), Jeff James Martin (vendor): sequence and checks.
- [EvolutionIQ](https://review.firstround.com/evolutioniq-path-to-pmf/): early OKRs.
- [Team and Execution](https://www.ycombinator.com/library/dR-how-to-start-a-startup-team-and-execution) and [Later-stage advice](https://www.ycombinator.com/library/4q-later-stage-advice-for-startups), Sam Altman: few goals, goal quiz.
- [Jay Parikh](https://review.firstround.com/the-fastest-way-to-learn-is-to-run-two-competing-bets-jay-parikh-evp-coreai-microsoft/): OKR failure modes. [Chesky](https://www.youtube.com/watch?v=4ef0juAMqoE): short budgeting.
