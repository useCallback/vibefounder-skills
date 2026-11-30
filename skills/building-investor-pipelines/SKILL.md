---
name: building-investor-pipelines
description: Builds and ranks an investor list with fit, real decision-maker, conflicts, intro path and expected value, and flags stale follow-ups and money not yet banked with a step-by-step calculation. Use when a founder asks "build my investor list", "who should I call first", "rank these investors", "next 20 investors", or "my pipeline is a mess". Not for writing emails (writing-investor-outreach) or sending them.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Building investor pipelines

Most lists are long, unranked, and full of people who cannot decide. The result is many meetings and no first check.

## Light path

Given a list, remove portfolio conflicts and wrong stage, mark who leads, sort by chance of being the first check × check size, and name the next five to contact.

## Ask

- Stage, sector, geography, check range, round type.
- Existing contacts and who can introduce them.
- Past investor talks with exact words and dates.
- Permission limits: which sources the agent may read.

Never invent a partner, a check size, or an email. Give the page that supports each row.

## Procedure

1. Write the filter: stage, sector, geography, check.
2. Gather a pool from portfolio pages, founders and public databases. Record the source for each.
3. Find the person who decides: board seats and lead announcements show partners. Mark associates as associates.
4. Tag bullseye, possible or reach; lead or follow.
5. Remove investors who hold a direct rival. Flag near rivals for a human decision.
6. Map the best intro path (ranking in `writing-investor-outreach`).
7. Guess p(any check) and p(first check). Keep guesses low; the founder signs them off.
8. Rank the list with `references/calculation.md`; show every step.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
9. Contact the top batch in parallel. Rescore each week from actions, not warmth.
10. Keep engaged investors who passed for the next round.

Checkpoint: no row is "active" without a dated next step. The calculation lists those that fail.

## Decision rules

- Expected value = chance × value. At the start weight the chance of being first (Graham). The calculation sorts this way.
- "We do not lead" scores zero until a lead exists; call last. Very price-sensitive investors also go last (Graham).
- Speed of decision has value.
- A cold email from an associate is low priority.
- Batches of 3 to 5 a day; follow up after 5 to 7 days, at most twice (Walsh).
- Intros from an investor who passed are weak (Graham, Seibel).
- Small angels who want many meetings cost more than they bring.

**How long should the list be?** Walsh has said 20, 100 to 150, and 200 in different texts; they fit together as batches of 20 inside a larger pool sized by `planning-raise-calendars`.

**Practise on weak targets?** A Techstars MD starts lower on the list; others want the best first in one dense week. Practise on three to five, then launch to the best.

## Mistakes to check for

- Mailing the top 25 at once with one text.
- A 300-name list and no weekly motion.
- Only famous firms.
- Pitching a competitor's investor.
- Counting verbal yes as raised. The calculation's `banked` line counts cash only.

## International founders

John Doerr notes a respected local backer can help reach US investors. Databases such as OpenVC were named by one founder; check coverage for your country. Mark funds that cannot invest outside certain entities.

## Output

| Investor | Decision-maker (source) | Fit | Lead? | Conflict | Intro path | p | Check | Next step and date |
|---|---|---|---|---|---|---|---|---|

Plus banked / promised / still to bank, the stale list, and this week's batch.

## Stop and limits

Public professional information only; no private personal data, no scraping behind a login, no guessed emails. Do not contact anyone. Probabilities are guesses; say so.

## Sources

- [How to Raise Money](https://paulgraham.com/fr.html), Paul Graham: expected value and lead rules
- [How to Build an Investor List in 30 Days](https://www.techstars.com/blog/founder-advice/how-to-build-an-investor-list-from-scratch-in-30-days), Steve Walsh (self-promotional) and [Don't Waste the Slow Days](https://www.techstars.com/blog/founder-advice/dont-waste-the-slow-days), Steve Walsh: 30-day build, next 20
- [The Art of the Investor Pitch Deck](https://www.techstars.com/blog/founder-advice/art-of-the-investor-pitch-deck-how-to-make-a-presentation-that-will-get-noticed-venture-capital-startups), Karin Klein and Ariel Poler: targeting beats deck
- [13 Things That Say "Don't Fund Me"](https://www.saastr.com/as-a-venture-capitalist-what-are-some-red-flags-that-would-make-you-reject-a-startup-immediately/), Jason Lemkin, SaaStr: know the investor and conflicts
- [The Seasons of Fundraising](https://nfx.com/post/fundraising-seasons), Omri Drory, NFX: partner fit
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: conflicts, opportunity cost
- [Top 10 Lessons From 100+ Founders](https://www.techstars.com/blog/founder-advice/inside-a-techstars-accelerator-top-10-lessons-from-working-with-100-founders), Techstars MDs: start lower on the list
- [AMA](https://stripe.com/guides/atlas/ama-john-doerr), John Doerr: local backers
- [Raising Money and Succeeding Long-Term](https://www.ycombinator.com/library/JM-how-to-start-a-startup-raising-money-and-succeeding-long-term), Jess Lee, Sequoia and Aaron Harris, YC (2017): tracking sheet with probability
- [Corra founder interview](https://www.techstars.com/blog/founder-advice/corra-founder-elya-lane-on-building-something-that-actually-saved-her-life), Elya Lane: tool mentions only
