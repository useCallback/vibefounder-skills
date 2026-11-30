---
name: auditing-market-definitions
description: Red-teams a market definition or competition slide and produces a verdict (real, falsely narrow, dishonestly broad), a rewritten market, a small starting market and a first durability table. Use when a founder says "is my market definition honest", "red-team my competition slide", "we are the only X in Y", "our TAM is a trillion", or asks how much of the company's value lies years away. Includes present-value steps. Not for a moat review in depth (testing-durability).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Auditing market definitions

Founders shrink the market until they are alone in it, or widen it until any share looks large. Both hide the real substitutes.

TAM means total addressable market: all the money spent on the need each year.

## Light path

Ask for the market sentence. Underline every "and" and every "or". Say which kind of lie it risks, and rewrite it with the substitutes a buyer really compares. Done.

## Ask

- The market sentence or slide.
- What buyers use instead today, including doing nothing and hiring a person.
- Who could be reached and won in the next 12 months.
- Any growth and margin numbers, with sources. Do not supply them yourself.

## Procedure

1. Write X, the value created, and Y, the share you keep, separately. They are independent: US airlines in 2012 took about $195B in domestic revenue yet were worth about a quarter of Google, which had just over $50B (Thiel, dated).
2. Classify the sentence:
   - *Intersection* (A and B and C): falsely narrow. Delete each qualifier the buyer ignores.
   - *Union* (A or B or C): dishonestly broad. Find the smallest segment you could dominate.
3. Rewrite the market as the real list of substitutes.
4. Choose the smallest market you could mostly win soon, and check how quickly it adopts.
5. Draw the next two rings outward and say what carries over.
6. Score now and in ten years: technology, network effect, scale, brand. For a network, say why user one benefits.
7. Say why you would be the last big mover, or how you stay ahead.
8. Compute the share of value after year N with [references/calculation.md](references/calculation.md), using three sets of guesses for growth, discount and fade. Report the range. High late value means that durability matters more than this year's growth.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
9. **Checkpoint:** read the rewritten sentence to a buyer. Would the buyer recognise it?

## Decision rules

- Thiel's bar: about ten times better on one key dimension. He calls the number somewhat arbitrary.
- A giant market on day one usually means a bad category definition (Thiel).
- Weigh market growth above current size (Altman). Answer: why now, why not two years ago, why too late in two years.
- Friendly ground for startups (Altman): one yes is enough instead of needing every yes; fast-changing markets; platform shifts.
- Many parts must fit together before the customer gets value: consider doing the whole thing (Thiel on vertical integration).

**Disagreements, kept apart: should competition stop you?**

| View | Who | Applies when |
|---|---|---|
| Avoid it | Thiel | Rivals are equals and you would fight on price |
| Rich, stale rivals prove that people pay | YC partners | Incumbents are paid for and neglected; you can clearly beat them |
| Rivals rarely kill you; unseen startups might | Graham | Existing rivals are slow |
| A crowded market is open | Yuan (Zoom) | Users dislike every option and you can be clearly better |

Thiel also distrusts lean iteration and surveys, while Blank and Rusenko insist on customer contact. Branch: large obvious technical leap, or unknown need?

## Mistakes to check for

- "Only X in Y" claims, or a trillion-dollar slide with no niche.
- Overvaluing growth because it is easy to measure.
- Technology replaced every couple of years, so no leader keeps the lead.
- Treating the present-value result as a valuation. It is a sensitivity exercise.

## Output

1. Original sentence and verdict.
2. Rewritten market with substitutes.
3. Starting market, adoption evidence, next rings.
4. X and Y in words, plus numbers only if sourced.
5. Durability table: now / ten years.
6. Late-value range with the assumptions shown.

## Stop and limits

Thiel argues for monopoly as an investor; use the tests, not the conclusion. Competition law is a legal matter: do not advise on it. This is not an investment valuation.

## Sources

- [Competition is for Losers (Peter Thiel)](https://www.ycombinator.com/library/dT-how-to-start-a-startup-competition-is-for-losers), [Competition is for Losers, video (Peter Thiel, 2014)](https://www.youtube.com/watch?v=3Fx5Q8xGU8k): X and Y, intersection and union, last mover, late value
- [How to Succeed with a Startup (Sam Altman)](https://www.ycombinator.com/library/89-how-to-succeed-with-a-startup): market growth, friendly ground
- [The Hardest Lessons for Startups to Learn (Paul Graham)](https://www.ycombinator.com/library/8w-the-hardest-lessons-for-startups-to-learn): rivals rarely kill
- [How Do Billion Dollar Startups Start (YC partners)](https://www.ycombinator.com/library/Li-how-do-billion-dollar-startups-start), [Numeral (Sam Ross, CEO)](https://www.ycombinator.com/library/d7-numeral-building-the-global-tax-platform): stale incumbents as proof of payment
- [How to Start a Startup: Introduction (Sam Altman, Dustin Moskovitz)](https://www.ycombinator.com/library/dQ-how-to-start-a-startup-introduction): why-now questions
- [How to Break a Monopoly (Eric Yuan, Zoom)](https://www.youtube.com/watch?v=hnPIrKg7JMU): entering a disliked crowded market
- [The Principles of Lean (Steve Blank)](https://www.youtube.com/watch?v=S4nCY0H4598), [How To Find Product Market Fit (David Rusenko, Weebly)](https://www.youtube.com/watch?v=0LNQxT9LvM0): the customer-contact side
