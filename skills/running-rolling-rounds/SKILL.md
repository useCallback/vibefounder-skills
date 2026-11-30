---
name: running-rolling-rounds
description: Plans a fundraising round that closes check by check, and writes decision memos for exploding offers, low prices, caps and lead investors. Use when a founder asks "should I raise the cap after the first checks", "I have an exploding offer", "nobody will lead", "take this low offer now or wait", or "how do I run a SAFE round". Not for cap-table math (modeling-dilution) or legal advice on terms.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Running rolling rounds

A round built as one fixed closing waits for a leader who never comes. A rolling round takes acceptable money as it arrives. The danger is different: telling different investors different things.

## Light path

One offer: write amount, instrument, price, conditions and deadline. Ask two questions. Is it acceptable if nothing better comes? Will the cash arrive without conditions? Two yeses: lean accept now. Stop.

## Ask

- Target, cash banked, written offers, terms of each.
- Minimum useful raise and walk-away price.
- What has been told to each investor.
- Lawyer-approved documents available or not.

## Procedure

1. Define tiers from `sizing-rounds`: what each amount buys.
2. Get the first substantial commitment; keep the paperwork standard.
3. Write the price rule before starting (for example: cap A for the first amount, cap B after). Tell everyone the same rule.
4. Take acceptable offers in the order they come. Raise the bar as the round fills.
5. When a large offer arrives, tell others truthfully that one exists, give a few days, and do not name the investor.
6. Before each change, rerun `modeling-dilution` with all checks so far.
7. If a lead-style investor is slow, send them true updates on new checks and keep taking small ones until a term sheet.
8. Close quickly; then follow `protecting-rounds-until-cash`.
9. Stop when what remains is mostly air.

Checkpoint: keep a log of material facts given to each investor. Any difference must be fixed the same day.

## Decision rules

- Acceptable now beats possibly better later, for small passive checks (Graham, "greedy").
- Offer with fewer than about three working days: push back and treat as a warning (Graham).
- Low offer: do not reject; hold as backup and slow down.
- Raising price for a person already in talks: only if willing to lose them.
- Very early eager investor: an uncapped note or SAFE with MFN (right to copy better later terms) can be simple. Model both outcomes.
- "More money later if you hit X" gives the investor a free option. Discount it.
- House rule joining Graham (take the first reasonable offer) and Altman (create competition): compete to reach one acceptable offer, then do not chase 30% more.

**First price.** Graham: as low as needed to start. Conrad began at $12 to 15M cap, then $9M filled in a week (one round). Lemkin and a16z warn against holding to a high number. A price that never clears is a no.

**Simple or tiered?** Graham prefers one simple rule. Techstars managers describe staged caps ($250K at $5M, then $7M, then $10M) and announcing less than wanted. Part of that rests on perceived scarcity. Use tiers only if each statement is true when made and the rule was announced.

## Mistakes to check for

- Waiting for a lead when the round could close without one.
- Two investors with different facts.
- Ending the search at a verbal yes.
- A cap that the next milestones cannot justify. An investor who refused a $5M cap later paid $15M (Graham): price moves with evidence.
- Too many tiny holders with signature rights.

## International founders

Standard SAFEs are US documents. Nathoo sees convertible notes more often outside the US. Check local instrument and investor rules first.

## Output

- Round plan: tiers, price rule, order, documents.
- Offer memo: terms, acceptable or not, dilution, risk, reply draft.
- Disclosure log.
- Stop condition.

## Stop and limits

Securities rules apply to who may invest and what may be said. Draft only; counsel reviews terms and side letters. Not reviewed by a lawyer. No invented interest or deadlines, even as "negotiation".

## Sources

- [How to Raise Money](https://paulgraham.com/fr.html), Paul Graham: greedy acceptance, exploding offers
- [High Resolution Fundraising](https://paulgraham.com/hiresfund.html), Paul Graham: price by timing
- [Investor Herd Dynamics](https://paulgraham.com/herd.html), Paul Graham: truthful competition
- [The Future of Startup Funding](https://paulgraham.com/future.html), Paul Graham and [The New Funding Landscape](https://paulgraham.com/superangels.html), Paul Graham: rolling close, tranches
- [Fundraising and the Investor Process](https://www.techstars.com/blog/founder-advice/inside-a-techstars-accelerator-fundraising-and-the-investor-process), Techstars MDs Barreto and Smithwick: staged tactics, flagged above
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: threshold cap story (Conrad)
- [The 16 Commandments of Raising Equity in a Challenging Market](https://a16z.com/the-16-commandments-of-raising-equity-in-a-challenging-market/), a16z Capital Network, 2023: do not anchor price
- [Later-Stage Advice for Startups](https://www.ycombinator.com/library/4q-later-stage-advice-for-startups), Sam Altman and [The 18 Mistakes That Kill Startups](https://www.ycombinator.com/library/8t-the-18-mistakes-that-kill-startups), Paul Graham: competition versus first reasonable offer
- [Understanding SAFEs and Priced Equity Rounds](https://www.youtube.com/watch?v=Dk6JNTDec9I), Kirsty Nathoo, YC CFO: notes outside the US
