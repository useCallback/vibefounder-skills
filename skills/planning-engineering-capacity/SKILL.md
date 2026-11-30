---
name: planning-engineering-capacity
description: Calculates how many engineers each squad can absorb, checks output and date hits, and plans the share of time for technical debt, rewrites and migrations. Use when a founder asks "how many engineers can we add without slowing", "why is velocity falling", "engineers demand a rewrite", "split debt versus roadmap", or "should we pause features". Not for choosing who to hire or for general company slowness (diagnosing-company-slowdown).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Planning engineering capacity

Adding engineers to code that few people understand slows everyone. Starving upkeep ends in a crisis rewrite. Plan both with the same dashboard.

## Light path

Ask for each squad: senior people, code condition, planned hires, dates hit, and time spent on upkeep. Say which squads can absorb nobody yet, and why.

## Ask

- Squads, engineers, how many are fully productive ("ramped").
- Announced customer improvements last month.
- Time split: keep running, debt or rewrite, new customer value.
- Dates promised and hit.
- Outages, limits, slow build/test/deploy, code hotspots.
- What engineers say must be rewritten, and what breaks if not.

Absorption is a judgement by the squad's senior engineers. Ask them; do not derive it from a formula.

## Procedure

1. Rate each code area: quality and available senior help.
2. Have each squad state how many new people it can absorb **at the current delivery rate**.
3. Set ramp expectations by role: engineers ship in week one; product and design get the strategy first.
4. Calculate the dashboard with `references/calculation.md` monthly.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Compare planned hires with absorption. Delay, move, or add senior help.
6. Fix build, test and deploy slowness and the worst hotspots before adding people.
7. Set the engineering-led share (table).
8. For a rewrite request: measure outages and limits; ask for the plan in chunks that can each ship; name rollback and milestones.
9. Compare parallel work with a full stop, including the cost of merging.
10. Keep a short list of validated user features during the work.
11. Check whether releases are outrunning sales' ability to explain them.

## Decision rules

| Evidence | Reading | Who |
|---|---|---|
| About 90% of dates hit | Expected | Epling, Vanta |
| 85% | Fine | same |
| 75-80% | Worrying | same |
| Normal condition | Reserve about 20% engineering-led | Cagan, 2007 |
| Bad condition | 30% or more | Cagan |
| Crisis | Inspect every line of work; keep 25-50% visible to users if possible | Cagan |
| Old, difficult code | Absorbs few, and needs senior people | Epling |
| Architecture choice | Prefer designs that make AI tools more often right | Artemis founders |

Branches:

- **Before product-market fit:** accept debt and prepare for the next scale step (Teespring's founder leans this way).
- **Scaled product:** keep a standing reserve (Cagan).
- **Full feature stop:** only if parallel work is worse. Canva stopped for about two years and later credited real-time collaboration to it; eBay rewrote in increments after near collapse. Two cases, opposite methods.
- **Lean or fast hiring?** Graham leans lean; Vanta reported adding 50 in a quarter. Both depend on absorption. GitHub hired too fast, then cut, in Epling's account.
- Rewrite estimates are often optimistic (Cagan). Plan with the estimate and a worse case (house rule: double).

## Mistakes to check for

- Counting people who have not ramped.
- Hiring fast, then layoffs as people become useful.
- Asking for dates and then punishing honest ones.
- A rewrite nobody outside can inspect.
- Feature pressure removing the reserve each quarter.
- Comparing squads with different work by announcements alone. Use each squad's own trend.
- Fewer than ten dates treated as a reliable rate (house rule).
- Sellers losing track: Vanta ships over 100 updates a quarter and its account executives lose track.

## Output

| Squad | Ramped / total | Announcements per ramped | Date hit % | Keep / debt / new | Absorb | Planned | Flag |
|---|---|---|---|---|---|---|---|

Then: hiring plan by squad and month, hotspot list, reserve policy, and for a rewrite a plan with shippable chunks, rollback, milestones and the features kept. State what is estimated.

## Stop / limits

Do not use the numbers to rank individuals. Security, safety or regulated systems need expert review. Headcount cuts: `planning-closure-or-layoff` and counsel; not reviewed by a lawyer or CPA. Check cost with `modeling-runway`.

## Sources

- [Jeremy Epling](https://review.firstround.com/executive-function-jeremy-epling-cpo-vanta/), CPO Vanta: absorption, dates, monthly split.
- [Engineering Wants to Rewrite](https://www.svpg.com/engineering-wants-to-rewrite/), Marty Cagan, 2007: 20%, 30%, crisis. Dated; verify.
- [Artemis](https://review.firstround.com/inside-artemis-ai-vs-ai-war-shachar-hirshberg-dan-shiebler-co-founders-artemis/): architecture and AI tools.
- [Canva](https://review.firstround.com/canvas-path-to-product-market-fit-2/), Cameron Adams: stop case. [Getting started](https://www.ycombinator.com/library/JL-how-to-start-a-startup-getting-started-getting-press-and-doing-things-that-don-t-scale), Walker Williams, Teespring: debt early.
- [D'Angelo](https://www.ycombinator.com/library/8B-how-to-start-a-startup-how-to-get-ideas-and-find-what-s-working): cycle time. [How to Start a Startup](https://paulgraham.com/start.html), Paul Graham: lean view.
