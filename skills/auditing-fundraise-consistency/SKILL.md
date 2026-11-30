---
name: auditing-fundraise-consistency
description: Compares a deck, website, LinkedIn, application, model and investor updates and lists every contradiction with exact edits and a send or do-not-send verdict. Use when a founder asks "do my materials match", "where do my deck and site contradict", "check before I send to investors", or "would an investor think this is the same company". Not for judging the story or design.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Auditing fundraise consistency

Investors read several surfaces and notice when they disagree. One contradiction in stage, amount or revenue costs more trust than a weak slide.

## Light path

Two documents only: compare stage, amount, customer and revenue. List differences and the edit. Stop.

## Ask

- Every surface with its date: site, deck, executive summary, application, company and founder profiles, financial model, last updates, data room index.
- Which facts changed on purpose and when.
- Who has final say on each fact.

## Procedure

1. Extract these facts from each surface: one-line description, customer, stage label, amount, instrument and cap, use of money, next milestone, revenue and users with date and definition, growth rate and period, team and full-time status, CEO, market number, competitors.
2. Build a matrix: fact by surface. Quote the words and location.
3. Mark each difference:
   - **Evolved**: older date, value changed for a known reason;
   - **Contradictory**: same period, different value;
   - **Undefined**: same word, different definition;
   - **Unsourced**.
4. The founder chooses the true value. The agent does not choose.
5. Write the canonical fact sheet: value, definition, date, owner.
6. Write exact edits for each surface.
7. Give the verdict. Run again before each outreach batch.

Checkpoint: stage, amount, customer and milestone must have no contradiction before "send".

## Decision rules

- Walsh's test: would people who each saw one surface think it is one company? If not, fix before the next meeting.
- Several funding tiers are allowed if each has its own use of money. Graham wants plans by amount; Walsh wants one story. Keep one story with explicit tiers.
- A changed metric definition must be announced, never replaced quietly. Investors compare old reports (NFX).
- Two people called CEO, or no clear CEO, is a stop. YC partners describe a Series A meeting that ended on it.
- A stale number is corrected with its date, not deleted from history.

## Mistakes to check for

- Pre-seed in the form, seed in the deck.
- Walsh saw an application asking $250,000 to $500,000 while the deck asked $4 million.
- GMV shown as revenue on one surface.
- "Revenue" as the next milestone in one place, "scale" in another.
- A part-time founder shown as full time.
- Two market numbers with different scope.
- A logo of a customer that ended its pilot.

## Output

| Fact | Surface A | Surface B | ... | Type | True value (founder) | Edit |
|---|---|---|---|---|---|---|

Plus the canonical sheet and a verdict: send / do not send, with the blocking items.

## Stop and limits

Read only files the founder provides and public pages. Do not edit live profiles. If a published number appears false, recommend correcting it with counsel's help, especially if investors relied on it. Not reviewed by a lawyer.

## Sources

- [Investors Don't Fund Confusion](https://www.techstars.com/blog/founder-advice/investors-don-t-fund-confusion), Steve Walsh, Techstars mentor: one-company test and surfaces
- [Investor Updates in Tough Times](https://nfx.com/post/investor-updates-tough-times), NFX: silent metric changes are noticed
- [Pitching Your Early-Stage Startup](https://stripe.com/guides/atlas/pitching), Stripe Atlas with YC input: metric definition errors
- [13 Things That Say "Don't Fund Me"](https://www.saastr.com/as-a-venture-capitalist-what-are-some-red-flags-that-would-make-you-reject-a-startup-immediately/), Jason Lemkin, SaaStr: odd metrics raise doubt
- [YC Group Partners' Worst Investor Meetings](https://www.ycombinator.com/library/JT-yc-s-group-partners-share-their-worst-investor-meetings), YC partners: unresolved CEO question
- [How to Raise Money](https://paulgraham.com/fr.html), Paul Graham: plans by amount
