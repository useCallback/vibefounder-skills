---
name: planning-raise-calendars
description: Turns cash, burn and conversion rates into a dated fundraising plan with zero-cash date, preparation dates, number of conversations, weekly hours, US season flags and stop rules, using a step-by-step calculation. Use when a founder asks "when do I start raising", "cash ends in 11 months", "how many investors do I need to talk to", "how long does a seed take", or "raise now or wait for fall". Not for choosing the amount or ranking investors.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Planning raise calendars

Founders start when cash is short and with 50 names for a 200-conversation job. This skill works backward from the zero-cash date, the day the bank balance reaches zero.

## Light path

Runway in months = cash ÷ average net burn of the last four months (not burn ÷ cash). Over 12: build. Under 12: prepare. Six or less: raise or cut now. Give the dates and stop.

## Ask

- Bank balance and the last three to six months' real fall in cash.
- Checks needed, usual size, and own conversion so far.
- Hours a week for raising and who runs the company meanwhile.
- Travel limits, home country, existing relationships.

## Procedure

1. Collect the inputs in `references/calculation.md` and work its steps.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
2. Show the base and conservative zero-cash dates. Share one; keep the conservative one for planning.
3. Place milestones on the calendar. A milestone landing two weeks after a season ends is a reason to move one of them.
4. Nine to twelve months out: story, deck, list, data room (`preparing-investor-diligence`).
5. Book the first meetings about three weeks ahead and ask warm contacts for the same week (Seibel).
6. Hold a small practice batch of 3 to 5 first, fix the pitch, then run the dense weeks.
7. Review the funnel weekly: contacted, met, second meeting, written, banked.
8. Set the stop rule now: after N qualified meetings with no written interest, pause, change evidence, not only slides.

Checkpoint: if the plan needs a raise to finish inside the last three months of cash, write the no-raise plan first.

## Decision rules

- Volume examples: Walsh, up to 200 half-hour talks over 3 to 6 months for pre-seed; Cain, 80 to 100 talks and four months; Slidebean, 142 pitches for $800k; Freshpaint, 160 investors, 39 yes, $1.6M in about 4.5 months. Examples, not benchmarks.
- Conversion reported by Techstars managers: 1 to 4% of calls become checks.
- US seasons (NFX): January to early March and Labor Day to Thanksgiving busy; summer thin but less crowded; late November and December almost dead. Ross of Numeral still closed in summer.
- Graham: five months of cash left means start now.
- NFX survey, March 2023: 40% of successful raisers took 3 to 5 months, 31% took 6 to 12, 49% of those who tried failed. Dated.
- No momentum at season end and enough runway: skip a season and change the story or numbers.

**Ten days or six months?** Front and some rolling SAFE rounds closed in days; Walsh and Freshpaint needed months. Short rounds had prior relationships or exceptional numbers. Plan for the norm.

**Dense or spaced?** Seibel and Techstars want density; Graham, citing Byun, wants time for the pitch to improve. The practice batch gives both.

## Mistakes to check for

- Forecasting from the plan instead of the bank.
- Counting existing investors as a rescue.
- Letting customer work collapse during the sprint.
- Reading silence as slow interest. See `tracking-investor-signals`.

## International founders

The seasons are US ones; check local holidays. NFX advises being physically present in the busy weeks. Recall raised about $2.5M from Canada after 1,000+ handwritten emails and 120+ investors, so remote is possible and slow.

## Output

- Dates table: zero cash (two versions), prepare, start, decide, stop.
- Funnel counts and hours per week.
- Two-week first-meeting schedule.
- Written stop rule and plan B date.

## Stop and limits

If runway is three months or less, go to `surviving-cash-crunches`. Do not book or email anyone. Season edges in the calculation are approximate.

## Sources

- [The Seasons of Fundraising](https://nfx.com/post/fundraising-seasons), Omri Drory, NFX: seasons, 12 and 9 month preparation
- [Your Pre-Seed Round Probably Won't Take 1-3 Months](https://www.techstars.com/blog/founder-advice/founders-your-pre-seed-round-probably-won-t-take-1-3-months), Steve Walsh: pre-seed volume and time
- [Six Non-Obvious Ways to Bootstrap](https://www.techstars.com/blog/founder-advice/give-first-week-six-non-obvious-ways-to-bootstrap-your-vision), Misti Cain, investor: 80 to 100 talks
- [Fundraising and the Investor Process](https://www.techstars.com/blog/founder-advice/inside-a-techstars-accelerator-fundraising-and-the-investor-process), Techstars MDs Barreto and Smithwick: conversion and density
- [Founder Sentiment Report, Post-SVB](https://nfx.com/post/founder-sentiment-survey-postsvb), NFX survey, 2023: 2023 durations
- [How Startup Fundraising Works](https://www.ycombinator.com/library/Il-how-startup-fundraising-works), Brad Flora, YC (YC created the SAFE): Freshpaint data
- [How to Talk to Investors](https://www.ycombinator.com/library/dc-how-to-start-a-startup-sales-and-marketing-how-to-talk-to-investors), Seibel, Caldwell, Younis and Bosmeny, YC lecture: three-week scheduling
- [10 Tips to Make Your VCs Calmer](https://www.saastr.com/10-tips-to-make-your-vcs-calmer-happier-and-on-your-side/), Jason Lemkin and [Knowing Your Zero Cash Date](https://www.saastr.com/knowing-and-sharing-your-zero-cash-date/), Jason Lemkin: zero-cash date and four-month average (one of his texts reverses the division)
- [How to Fund a Startup](https://paulgraham.com/startupfunding.html), Paul Graham and [How to Raise Money](https://paulgraham.com/fr.html), Paul Graham: five-month rule, pitch evolution
- [The Founder's Guide to Discipline](https://review.firstround.com/the-founders-guide-to-discipline-lessons-from-fronts-mathilde-collin/), Mathilde Collin, Front and [AMA](https://stripe.com/guides/atlas/ama-heidi-zak), Heidi Zak, ThirdLove: fast rounds, month-by-month pattern
- [Seed Funding](https://www.youtube.com/watch?v=4RAs9Y5wwDo), Slidebean CEO (promotes Slidebean), [Recall.ai interview](https://www.ycombinator.com/library/d8-recall-ai-unlocking-the-world-s-conversations), Recall founders, [Numeral interview](https://www.ycombinator.com/library/d7-numeral-building-the-global-tax-platform), Sam Ross, Numeral CEO: single-company volumes
- [AMA](https://stripe.com/guides/atlas/ama-marc-andreessen), Marc Andreessen: 3 to 4 months from introduction to cash
