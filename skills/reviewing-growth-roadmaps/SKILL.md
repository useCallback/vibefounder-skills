---
name: reviewing-growth-roadmaps
description: Marks each item of a growth or marketing plan keep, reframe, cut or do with an honest forecast, checks if A/B tests can finish, and ranks fixing old flows against building new things. Use when a founder says "cut what will not move growth", "should we hire a head of growth", "our CMO wants a rebrand to drive signups", "new product or fix our 9% signup completion" or "how long will this A/B test take". Not for a single channel test (testing-growth-channels).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Reviewing growth roadmaps

Growth lists fill with button colours and redesigns because they are easy to name. Check each line against a problem, a metric and whether the result could ever be read.

## Light path

One item: ask what user problem it solves, what metric moves, and how many people meet it each week. Give one of four labels with a sentence. Stop.

## Ask

- The list, with owner and cost per item.
- Weekly people entering each flow, and completion rates.
- Retention shape; share of new users from sources you own (product, word of mouth, email) against rented ones (ads, search, marketplaces).
- What was tried and learned.
- Margin per retained customer.

## Procedure

1. For each item write problem and metric. No problem: reframe. "Simplify onboarding" becomes "new users do not know what to upload first".
2. Match against the weak list.
3. Decide how to read it: test, before and after, or just ship.
4. For a test: compute size and weeks with `references/calculation.md`. Use the lift you believe, not the one that makes it fit.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Put fixes and new things into one list. Rank with part 2 of the same file. Halve your first confidence (house rule).
6. Watch users with a prototype before building the top item.
7. Reserve time for a new source of growth.
8. Any redesign: forecast a dip and 3-6 months of recovery work.
9. Give every item a label and a forecast. Compare a month later.

## Weak list (Elena Verna)

Colour tests; one-off emails; extra sign-in buttons as growth; removing steps until meaning is lost; copying a rival's flow, which may be a losing test or ten years old; rebrand for signups. The best redesign result she has seen was neutral.

## Decision rules

- Hire for growth only after retention exists and there is data to experiment. A growth team will not reverse decline and might lift 10-15% at best (Verna).
- If the sample cannot be reached in about a month, use before and after readings at 24 hours, 7 and 28 days, or decide without a test.
- Keep 20-25% of the year for new loops, with no revenue goal at first. Start something new about every 18 months; expect a large new source about every five years; loops tend to fade in 5-7 years. (Verna, experience, not research.)
- Benchmark only after matching definitions. Ask someone who solved it before starting from zero.
- 9 to 18 completions per 100 doubles that flow's revenue, if price and retention hold (Marty Cagan's illustration).

**Hire growth early?** Peter Deng does, because it forces measurement. Verna waits. Condition: volume of data, and whether retention holds.

**Is before and after good enough?** Gustaf Alstromer warns it mixes in other causes and wants A/B for hard decisions. Verna tests only high-stakes, high-traffic ones. Condition: cost of being wrong and traffic.

**Does sign-up work matter?** Alstromer: major. Verna: extra buttons only move people between methods. Condition: is something broken, or already fine?

**Optimise or innovate?** In AI categories Verna reports about 95% innovation, 5% optimisation at her company.

Examples: Dropbox sharing drove over half of acquisition. Miro's template library had no targets for about 18 months. At Airbnb a renamed invite button gave +14% and a custom share sheet +40%, and the room had guessed wrong.

## How to read a test

- Fix the metric, sample and end date first. Do not stop early because it looks good.
- Read one primary metric and one guard, such as refunds or retention.
- Count people who entered the test, not all visitors.
- 1 of 20 useless tests will look like a win at the usual 5% level.

## Mistakes to check for

- Buying more traffic for a broken flow.
- "The old product is too complex" as the reason for a new one, with the same weak process.
- Item with a metric nobody measures.
- Ten small tests on 800 weekly visitors.
- All growth from one rented source.
- Friction removed that also removed understanding.

## International

Split by language and payment method before judging a flow. Low completion in one country may be a local failure (auditing-checkout).

## Output

1. Table: item, problem, metric, label, how it will be read, forecast, owner.
2. Test feasibility per item in weeks.
3. Ranked fix-or-new list with assumptions.
4. Split: optimise, new loops, must-do; owned against rented share.
5. Two things to stop this week.

## Stop

Missing flow counts: return the logging list, no ranking. Do not run experiments or change the site. Never test something you would refuse to ship (see automating-growth-experiments).

## Sources

- [Tactics that never work](https://www.youtube.com/watch?v=IHwS2By9UKM), Elena Verna: list, portfolio, timing.
- [Get users and grow](https://www.youtube.com/watch?v=T9ikpoF2GH0), Gustaf Alstromer: test view, Airbnb figures.
- [ChatGPT to Instagram](https://www.youtube.com/watch?v=8TpakBfsmcQ), Peter Deng: early growth hire.
- [Build new or fix old](https://www.svpg.com/build-new-or-fix-old/), Marty Cagan 2007: one list, 9 to 18.
- [AI growth playbook](https://www.youtube.com/watch?v=6qAB6aUMIeA), Elena Verna: giveaways and AI context.
