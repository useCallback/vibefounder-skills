---
name: auditing-founder-time
description: Compares a founder's calendar with ranked priorities and produces an hours table, a mismatch list and a new weekly rhythm with protected build or selling blocks. Use when someone says "audit my calendar", "does my week match my priorities", "protect my deep work", "split maker and manager time", or "set up my weekly rhythm". Not for choosing the single company bottleneck (finding-the-bottleneck) or deciding what to hand off (deciding-what-to-delegate).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Auditing founder time

Founders believe their week follows their priorities. The calendar often says otherwise, and the gap stays hidden until somebody adds up the hours.

## Light path

For a quick check, ask for the top three priorities and last week's hours by category. Show whether the first priority has the most hours, then move one block. Stop there.

## Ask

- Priorities, ranked, written **before** the calendar is opened.
- A month of calendar data if possible; one week gives only an indication.
- Whether the founder is mainly building, selling or managing.
- Fixed limits such as family time, health, time zones.

Do not guess what an event was for. Mark it uncategorised and ask.

## Procedure

1. Write down the ranked priorities and one company metric. Do not edit them later to fit the hours.
2. Label each event with a category, and as `meeting` or `solo`. Also tag editing (improving others' work) versus writing (making it yourself).
3. Collect the inputs and follow `references/calculation.md` step by step.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Fix overlaps and uncategorised events before quoting any number.
5. Show the mismatches. For each, propose one move, one decline and one deletion.
6. Redraw the week:
   - cluster meetings together, as office hours or in one half-day;
   - keep half-day or longer blocks for building, and the same for selling;
   - put the task list before the inbox;
   - reserve a weekly slot for thinking.
7. Set the rhythm: Monday goals for direct reports; one weekly results note in a fixed format that includes misses; Friday 15 minutes comparing next week with the goals.
8. Repeat the audit next month. Compare with the same categories.

## Decision rules

| Situation | Rule | Who |
|---|---|---|
| Recruiting is called the top priority | Expect about 25% of time on it | Rabois, Altman |
| Product works and hiring is urgent | Share can rise; Moskovitz reported 40-45% at Asana (one company) | Altman talk |
| Founder is building | One meeting can cost half a day; batch meetings at the edge | Graham |
| Early team, coding or selling | Eight-hour blocks for each, meetings before lunch | Seibel and Caldwell |
| Managing people | Weekly one-to-ones, never rarer than monthly; the report owns the agenda; five to seven direct reports | Rabois |
| Daily list | Two or three real priorities | Altman |
| Calendar fills by itself | Schedule from strategy, not from incoming requests | Chesky |

Tradeoffs to show, not settle:

- **Guard time or turn up?** Graham guards build time. Lemkin does 8-10 customer Zooms a week, and Altman travels for deals in doubt. Choose by the size of the deal and whether the founder is the builder.
- **Meetings early or late?** Graham put business at the end of the day; Seibel and Caldwell say before lunch. Choose the side away from the founder's best hours.
- **How many hours?** Techstars managing directors describe a 50-hour view; Arora aims for 60 and rejects "996" (9am to 9pm, six days). Others describe all-consuming work. These are personal choices, not benchmarks.
- **Daily or weekly metric note?** Front moved from daily to weekly. Match it to data volume and its emotional cost.

Other useful rules: Sager (Plaid COO) keeps about 20% for work he loves after scale. Altman advises a low-friction paper system: a 3-12 month page, a daily page and one list per person. Keep some unplanned contact; Altman says he once kept 10-15 hours a week for it.

## Mistakes to check for

- Priorities rewritten after seeing the hours.
- Goals with no calendar time behind them.
- Building elaborate note systems before customers exist.
- Hiding a weak main metric behind a new project.
- Copying another CEO's exact ritual. Front's schedule fits Front.
- Putting a manager's schedule on people who build.
- Relying on willpower instead of site blockers and closed inboxes.

## Output

1. Ranked priorities and the one metric.
2. Table with category, hours, share, hour rank, priority rank.
3. Up to five mismatches, each with a calendar change.
4. Next week's block plan and the list of things to decline.
5. Date of the next audit, and the data window used.

## Stop / limits

Do not accept, decline or move events; draft only. If the founder mentions exhaustion or health trouble, use `planning-founder-support` before adding work. Related: `finding-the-bottleneck`, `deciding-what-to-delegate`.

## Sources

- [How to Operate](https://www.ycombinator.com/library/dY-how-to-start-a-startup-how-to-operate), Keith Rabois: audit, one-to-ones.
- [Team and Execution](https://www.ycombinator.com/library/dR-how-to-start-a-startup-team-and-execution) and [How and why to start](https://www.ycombinator.com/library/7e-how-and-why-to-start-a-startup), Sam Altman: recruiting share. [Later-stage advice](https://www.ycombinator.com/library/4q-later-stage-advice-for-startups): paper system.
- [Maker's Schedule](https://paulgraham.com/makersschedule.html), Paul Graham.
- [Founder's Guide to Discipline](https://review.firstround.com/the-founders-guide-to-discipline-lessons-from-fronts-mathilde-collin/), Mathilde Collin, Front: Friday check, weekly note.
- [7 Best Pieces of Advice](https://www.saastr.com/7-best-pieces-business-advice-given/), Jason Lemkin. [Eric Sager](https://review.firstround.com/executive-function-eric-sager-coo-plaid/), Plaid.
- [Productivity tips](https://www.ycombinator.com/library/K5-yc-s-group-partners-share-productivity-tips-and-advice-on-actually-getting-things-done), YC partners. [Get things done](https://www.youtube.com/watch?v=ephzgxgOjR0), Seibel and Caldwell.
- [Chesky](https://www.youtube.com/watch?v=4ef0juAMqoE), [Arora](https://www.youtube.com/watch?v=yco9JP0PyLM), [Altman on projects](https://www.youtube.com/watch?v=uEl2KUZ3JWA), [Techstars lessons](https://www.techstars.com/blog/founder-advice/inside-a-techstars-accelerator-top-10-lessons-from-working-with-100-founders): tradeoffs. YouTube items come from auto-captions; verify numbers.
