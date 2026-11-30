---
name: explaining-term-sheets
description: Explains a term sheet's control and money terms, maps who decides what, and calculates exit payouts with liquidation preferences using a step-by-step calculation. Use when a founder asks "who controls us after this term sheet", "what is 1x participating", "what do I get if we sell for $10M", "explain these terms", or "which terms should I negotiate". Not legal advice and not for drafting or signing.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Explaining term sheets

A term sheet lists the main terms of an investment. Founders read price and skip two things that decide bad outcomes: who can say no, and who is paid first.

## Light path

One preference question: with 1x non-participating, the investor takes the larger of their money back or their share as common. Work one exit with `references/calculation.md`, show the result, stop.

## Ask

- The term sheet and current charter, cap table, earlier preferences.
- Board seats now and proposed. Founder vesting.
- Exits to test: below money raised, equal, and well above.

## Procedure

1. Extract: board seats, vetoes (protective provisions), information rights, vesting and acceleration, pool, preference, participation, anti-dilution, drag-along (forced sale joining), pay-to-play, no-shop, tranches.
2. Build the vote table: for hire/fire CEO, budget, new round, sale, who can approve and who can block.
3. Run four cases: normal growth, flat, distress, sale.
4. Collect the inputs in `references/calculation.md` and work its steps for at least four exits.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Find the exit where each class converts, and the range where founders get nothing.
6. Mark where investor and founder interests differ, with the reason.
7. Sort: must change, trade, accept. Write a counsel question for each.

Checkpoint: payouts add up to the exit. Add them up each time; also check debt and fees were removed first.

## Decision rules

- Graham's older pattern after Series A: two founders, two investors, one independent, or 1/1/1. Verify current practice.
- Votes are rarely split, but losing the majority changes every talk (Andreessen, Conrad).
- Vetoes matter beyond seats. Vesting becomes a control lever when investors hold the board.
- Founder control matters most when growth falters. When it goes well, founders usually have power.
- "It is standard" is not a reason. Ask which harm the clause prevents.
- A portfolio investor may prefer a large outcome or none; a founder may prefer a safe sale.
- Tranches: the investor holds an option on the rest.
- A clean lower price can beat a high price with structure (a16z).
- Kawasaki thinks control terms get too much attention; Graham and NFX disagree in different ways. Use the distress case to decide which terms matter here.

## Mistakes to check for

- Only modeling the great exit.
- Anti-dilution left out of the down-round case.
- No protection if a founder is fired.
- Thinking the company's lawyer represents the founder personally.
- Earlier preferred classes forgotten in the waterfall.
- Employee options counted without their strike price (not modeled).

## International founders

Share classes, director duties and forced-sale rules differ. If the holder is a foreign parent, do the analysis at that parent with local counsel.

## Output

| Term | Plain meaning | Case where it hurts | Must / trade / accept | Counsel question |
|---|---|---|---|---|

Plus the vote table, payout table by exit, and three negotiation priorities with reasons.

## Stop and limits

Not reviewed by a lawyer. Binding effect, tax and securities questions go to counsel before any reply. Dividends, escrow, earnouts and option strikes are not modeled. Do not recommend signing.

## Sources

- [Founder Control](https://paulgraham.com/control.html), Paul Graham: board norms (2010, dated)
- [The Hacker's Guide to Investors](https://paulgraham.com/guidetoinvestors.html), Paul Graham and [How to Fund a Startup](https://paulgraham.com/startupfunding.html), Paul Graham: conflicts, vesting, preferences, ratchets
- [How to Run an Early Stage Board Meeting](https://nfx.com/post/how-to-run-board-meetings-early-stage), Omri Drory, NFX: duty and conflict
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: votes and leverage
- [The New Funding Landscape](https://paulgraham.com/superangels.html), Paul Graham: angel versus Series A control
- [The 16 Commandments of Raising Equity in a Challenging Market](https://a16z.com/the-16-commandments-of-raising-equity-in-a-challenging-market/), a16z Capital Network, 2023: structure effects
- [Top 10 Mistakes Entrepreneurs Make](https://www.youtube.com/watch?v=IBt_z2ZZSLI), Guy Kawasaki: control overrated view
