---
name: sizing-rounds
description: Builds a raise amount from risks and milestones, with zero, small and full funding tiers, dilution and the next round's price, using a step-by-step calculation. Use when a founder asks "how much should I raise", "build my use of funds", "what must be true before the next round", or "is 18 months enough". Not for converting SAFEs (modeling-dilution) or deciding whether to raise (assessing-fundraise-readiness).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Sizing rounds

Amounts copied from peers or divided by 24 become a burn target nobody chose. Size the round to the risks it removes.

## Light path

Graham's 2013 ceiling: hires × cost per person-month × 18, plus special costs. His $15k is a US figure; use a local loaded cost. Give the result as an upper bound, not a recommendation.

## Ask

- Cash, burn, contracted income, team cost per person-month (salary plus taxes and tools).
- What the next investor must see. Ask for evidence, not a guess.
- Any price already discussed.
- How long this founder's raises really took.

## Procedure

1. List every risk: team, product, technical, launch, acceptance, revenue, cost of sale, spread, hiring.
2. Order by what kills the company first or what the next investor must see removed.
3. Give each a milestone with a yes/no test and the cheapest way to run it.
4. Cost each in headcount-months plus other cost.
5. Define three tiers: zero (reach profit with no money), small, full.
6. Add a buffer for raising again. The calculation defaults to 6 months of ending burn.
7. Work the steps in `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
8. Check the price trap: the output shows the next pre-money implied by this post-money. Can the milestones support it?
9. Work back from the round after next to set goals, then a 13-week plan with a weekly number (Techstars).
10. Write the history line: past money, milestones hit, risks removed, what this money removes.

Checkpoint: every dollar in the tier maps to a milestone or the buffer. Delete what does not.

## Decision rules

- Capital-heavy companies: be nearly exact, because over-raising compounds dilution (Andreessen).
- Fast-growing company in a bad market offered more: a16z (2023) favours size over dilution.
- Very early and cheap: a Seedcamp panel (2009) and Conrad favour the smallest runway that reaches proof.
- Runway horizon: Jess Lee suggests 12 to 18 months; Petersen prefers about three years even with more dilution; Slidebean used about 18. Longer fits long sales cycles or slow science; shorter fits fast proof.
- Graham's trap: $30M post means the next pre-money should be at least $50M.

**Name a number?** Graham says avoid a fixed amount and present plans. Seibel says know amount, instrument, cap and minimum check. Walsh wants one clear ask. Use tiers in early talks with mixed check sizes; give exact terms in a final ask to a qualified investor.

Start with a lower public target only if every statement about it stays true.

## Mistakes to check for

- Use of funds listed by category ("40% engineering") with no milestone.
- Straight-line hiring and revenue.
- Dividing the raise by months and spending it evenly.
- Counting unsigned revenue as cash.
- A price the next milestones cannot justify.

## International founders

Replace US loaded costs. If salaries are in another currency, add the FX case from `modeling-runway`.

## Output

| Risk | Milestone and test | Headcount-months | Other cost | Tier |
|---|---|---|---|---|

Then: three tiers with amount, months, dilution, next-price check; the 13-week plan; one paragraph for the pitch.

## Stop and limits

Price, securities terms and tax need counsel. Not reviewed by a lawyer or CPA. The tiers are planning numbers; do not send them to investors without the founder's review.

## Sources

- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: risk layers, precision for capital-heavy firms (Andreessen), smallest runway (Conrad)
- [How to Raise Money](https://paulgraham.com/fr.html), Paul Graham: ceiling formula, plans by amount, step-up trap
- [The 16 Commandments of Raising Equity in a Challenging Market](https://a16z.com/the-16-commandments-of-raising-equity-in-a-challenging-market/), a16z Capital Network, 2023: size over dilution in a hard market
- [The Right and Wrong Way to Spend Money](https://www.ycombinator.com/library/M9-the-right-and-wrong-way-to-spend-money-at-your-startup), YC partners: do not divide the raise by 24
- [Inside Week 1](https://www.techstars.com/blog/founder-advice/inside-week-1-a-sneak-peek-into-the-techstars-accelerator-experience), Techstars MDs Camhi and Luchsinger: work back from the round after next
- [Six Non-Obvious Ways to Bootstrap](https://www.techstars.com/blog/founder-advice/give-first-week-six-non-obvious-ways-to-bootstrap-your-vision), Misti Cain, investor: milestone-based model
- [Seedcamp Week 2009, Day 3](https://seedcamp.com/views/seedcamp-week-2009-day-3-highlights/), Seedcamp panel: smallest early runway (2009)
- [Raising Money and Succeeding Long-Term](https://www.ycombinator.com/library/JM-how-to-start-a-startup-raising-money-and-succeeding-long-term), Jess Lee, Sequoia and Aaron Harris, YC (2017) and [Scaling a Startup From Zero to $8B](https://www.ycombinator.com/library/Jo-garry-s-channel-flexport-ceo-ryan-petersen-on-scaling-a-startup-from-zero-to-8b), Ryan Petersen, Flexport: 12 to 18 months versus three years
- [How to Talk to Investors](https://www.ycombinator.com/library/dc-how-to-start-a-startup-sales-and-marketing-how-to-talk-to-investors), Seibel, Caldwell, Younis and Bosmeny, YC lecture: know the exact ask
