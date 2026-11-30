---
name: running-product-cycles
description: Plans a one or two week product cycle from a metric, with graded ideas, written specs and a discovery track. Use when a founder says "plan our next two-week cycle", "we argue for weeks about features", "facilitate the planning meeting" or "should sprint one be our prototype?". Not for one contested decision, see resolving-product-disputes, or delivery delays, see finding-build-bottlenecks.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Running product cycles

Prevents long arguments, unwritten specs and a build where measurement is added too late.

## Light path

Ask for one metric and the five loudest ideas. Grade them easy, medium or hard, choose a set that fits the week, and write one line of expected effect each.

## Ask

- Metric now, three months ago and at the start.
- Engineers, days available, release constraints.
- Ideas, open bugs, tests, and what users did last week.

## Procedure

1. Show the metric: now, three months ago, start.
2. Pick one lever, for example new users, retention or content.
3. Brainstorm with every idea written; analytics open.
4. Split into features, fixes, tests.
5. Grade: hard takes one engineer most of the cycle; medium a day or two; easy several a day.
6. For hard ideas ask which part is both useless and hard. Remove it.
7. Choose hards by effect on the metric, then mediums, then easies, within days available.
8. Write each: what it means, events to log, expected change.
9. Assign. No more planning meetings until done. New ideas wait for the next cycle.
10. Review: shipped, expected change, actual change, keep or stop.

## Decision rules

- Cycle: one week on the web, two with app store delay (Seibel). Start with 5-10 events with names anyone can read.
- Iterate: same customer and problem, new solution. Pivot: customer or problem changes; rare. Expect about two years rather than two months.
- **How to choose?** Seibel by metric effect. Rusenko by the biggest unknown when looking for a leap. House rule: use unknowns before fit, metric effect after.
- **Discovery ahead of delivery?** For an established team: product and design work one or two cycles ahead with throwaway prototypes, an engineer checks cost, and real users test before anything is built (Cagan, 2007). Test in hours or days, not a sprint. Two-person teams can do both in one cycle.
- **Batch or ship often?** Cagan batches for users with fixed workflows; Hu favours continuous launches. Condition: do changes break how users work?
- Product owns what, engineering owns how (Patton, via Cagan).
- Justin.tv argued three months over a background colour; gamers were about 20% of its traffic for years before anyone asked them. Ask your largest odd segment.

## Mistakes to check for

- Three-month cycles; only large bets.
- Adding events after release.
- Product telling engineers how to build.
- Constant interface change that upsets users.

## Output

1. Metric line and chosen lever.
2. Board: idea | type | grade | expected effect | chosen or not.
3. Spec per chosen item: meaning, not included, events, expected change, owner.
4. Capacity sum: graded days against days available.
5. Review agenda with blanks for actual change.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not invent metric values or estimates; leave blanks. If no metric is trustworthy, plan the measurement first. Draft only.

## Sources

- [Michael Seibel, Building Product](https://www.youtube.com/watch?v=C27RVio2rOs): whole cycle and Justin.tv. [How to Plan an MVP (Michael Seibel, YC)](https://www.youtube.com/watch?v=1hHMwLxN6EM): iterate versus pivot.
- [David Rusenko, Weebly](https://www.youtube.com/watch?v=0LNQxT9LvM0): biggest unknown. [Marty Cagan, agile environment (2007)](https://www.svpg.com/product-management-in-an-agile-environment/): discovery ahead. [Marty Cagan, Patton's advice](https://www.svpg.com/pattons-advice-for-product-managers/): what and how.
- [Diana Hu, YC](https://www.ycombinator.com/library/Is-tips-for-technical-startup-founders): continuous launching.
