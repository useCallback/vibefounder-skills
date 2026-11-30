---
name: checking-venture-fit
description: Tests whether a company can fit venture capital math using bottom-up market size, ownership and fund-return arithmetic worked step by step, and names a better money source if not. Use when a founder asks "is my market big enough for VC", "why do funds keep passing", "does $2M at $20M post work for this fund", or "are we a venture company or a small business". Not for valuing the company or predicting success.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Checking venture fit

A good business can be a bad fund investment. Founders then spend months hearing vague refusals that were arithmetic. This skill shows the arithmetic first.

## Light path

One fund, one offer: ownership = check ÷ post-money; exit needed to return the fund = fund size ÷ ownership at exit. A $100M fund holding 10% at exit needs a $1B sale just to return itself. Say if that exit is plausible for this market and stop.

## Ask

- Who pays, how many of them exist, how often, how much, and gross margin. Source for each.
- Target funds: size, normal check, stage, stated ownership wish.
- Offer terms if any.
- How many extra staff each extra customer needs.
- What the founder wants: exit, dividends, or neither yet.

Unknown counts stay unknown; show a range, never a made-up point.

## Procedure

1. Build revenue from the bottom: customers × share × uses per year × revenue per use. Use the customers the product can serve, not the sector's headline.
2. Collect the inputs in `references/calculation.md` and work its steps. Do low and high cases.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. Compare with NFX's screen: price × units × gross margin of at least $100M a year when mature.
4. For each fund, read ownership bought, required exit, and whether it is inside that fund's band.
5. If it fails, try changing in this order: investor type, check size, price, then the market steps. Do not inflate the customer count.
6. Write a path of plausible hops to the large market, each with the evidence that unlocks it.
7. Give one of three verdicts: VC-scale, angel-scale, or not equity-funded.

Checkpoint: the founder must be able to defend every input aloud.

## Decision rules

- Ownership appetite reported by NFX in 2025 (verify): seed 10 to 30%, Series A 15 to 25%. A $5M check at $100M post buys 5%, which is below that.
- Garry Tan's test: a credible way to $100M revenue in 5 to 10 years.
- Revenue that only grows with payroll is usually not a venture fit (Slidebean's CEO). Consider a capital partner who brings clients, customers, or debt.
- $500k for 10% implies $5M post. An investor wanting 10x needs about $50M in 5 to 7 years, before later dilution (Slidebean).
- If no path exists, some angels accept a smaller exit at a low price (Graham).
- YC's bootstrap test: raise venture only if money is needed up front and a return near 100x is plausible.

**How big must it be?** Slidebean uses 10x; Seibel says funds look for $10B or more. Separate by investor: an angel's math and a large fund's math differ.

**Show market size in the pitch?** Graham (2006) would skip it in a short demo, and a Seedcamp panel would cut exit analysis. Seibel, Stripe, Techstars and Tan want it. Use one tight calculation in writing or a 30-second pitch; leave exit math out of the deck.

## Mistakes to check for

- A trillion-dollar sector quoted for a narrow product.
- A percentage taken "because it is only 1%".
- Required exit computed with today's ownership instead of ownership after dilution. The calculation's 60% retained default is a house assumption.
- Reading "venture-scale" as "will succeed". Andreessen (about 2014) put nearly all returns in about 15 companies a year.

## Output

- Market table: input, value, source, low/high.
- Fund table: ownership, in band, exit needed.
- Verdict in one line, and the one input that changes it.
- If not VC-scale: ranked alternatives, linked to `funding-without-equity`.

## Stop and limits

This is screening arithmetic. It ignores preferences, taxes, fees and time. Do not tell the founder their company is worth a number. No investment or tax advice.

## Sources

- [A Scientific Approach to VC](https://nfx.com/post/scientists-view-vc), Omri Drory, NFX: revenue screen, fund-return math
- [The Seasons of Fundraising](https://nfx.com/post/fundraising-seasons), Omri Drory, NFX: ownership bands
- [Pitching Your Early-Stage Startup](https://stripe.com/guides/atlas/pitching), Stripe Atlas with YC input: narrow segment estimation
- [Tips for Applying to YC](https://www.ycombinator.com/library/J7-garry-tan-s-tips-for-applying-to-yc), Garry Tan, YC: $100M revenue test
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad and [AMA](https://stripe.com/guides/atlas/ama-marc-andreessen), Marc Andreessen: outlier statistics, stage criteria
- [How To Invest In Startups](https://blog.samaltman.com/how-to-invest-in-startups), Sam Altman: size in ten years
- [The Hacker's Guide to Investors](https://paulgraham.com/guidetoinvestors.html), Paul Graham and [Black Swan Farming](https://paulgraham.com/swan.html), Paul Graham: angels versus funds, concentration of returns
- [The Art of the Investor Pitch Deck](https://www.techstars.com/blog/founder-advice/art-of-the-investor-pitch-deck-how-to-make-a-presentation-that-will-get-noticed-venture-capital-startups), Karin Klein and Ariel Poler: oversized market example (Poler)
- [Mini Seedcamp Prague panel](https://seedcamp.com/views/winners-and-action-from-mini-seedcamp/), Seedcamp: leave out exit analysis
- [Startup vs Small Business](https://www.youtube.com/watch?v=k26DOtwPN7s), Slidebean CEO: payroll test and 10x example
- [YC's Essential Startup Advice (video)](https://www.youtube.com/watch?v=A35jCapHmug), Michael Seibel, YC and [Should Your Startup Bootstrap or Raise Venture Capital?](https://www.youtube.com/watch?v=D81y-kh11oI), YC: scale and bootstrap tests
