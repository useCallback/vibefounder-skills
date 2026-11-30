---
name: evaluating-equity-trades
description: Produces a break-even calculation and sensitivity table for giving equity to a hire, adviser, accelerator or investor, using Paul Graham's equity equation. Use when a founder asks "is 7% for this accelerator worth it", "how much equity for this engineer", "an adviser wants 1%" or "what improvement justifies this dilution". Not for cap table rounds or SAFEs (modeling-dilution) or pay bands (building-compensation-frameworks).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Evaluating equity trades

Prevents giving shares without asking how much better the whole company must become.

## Light path

Required improvement = 1 / (1 - n) - 1, where n is the fraction given. 7% needs about 7.5%; 30% needs about 42.9%.

## Ask

- Equity fraction, or believed improvement, and who believes it.
- Annual cash pay; whether it already includes overhead.
- Valuation, its date and source.
- Vesting, duties, time, alternatives; for investors, whether they already own shares.

## Procedure

1. Define the improvement as company value with this person or deal, compared with without.
2. For an offered percentage, calculate the break-even uplift with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. For a hire, use the same file: compute (i-1)/i, divide by 1 + the profit the company keeps, then subtract cash cost x overhead / valuation.
4. Read the sensitivity rows. If small changes in belief flip the answer, report a range.
5. List what would make the improvement real, with evidence and date.
6. Add vesting, cliff, termination and IP terms for counsel.
7. Check against the level band and pool (see `building-compensation-frameworks`).
8. Compare alternatives: cash, smaller scope, trial, advisory hours, no deal.

## Decision rules

- Accept if your remaining stake should be worth more than your whole stake before (Graham, 2007).
- Graham's example keeps 50% profit for the company: i 1.2, $60k pay at 1.5 overhead, $2M valuation gives 16.7%, then 11.1%, then 6.6%.
- Investors who already invested should not get extra adviser stock for ordinary help (YC).
- **Formula or rule of thumb:** formula gives reasons; the 10% for the first ten rule is a ceiling check (Nathoo). If they conflict, use the lower number until the difference is explained (house rule).
- Negative result means cash alone already exceeds the estimated benefit at that valuation; check inputs before concluding.
- A wide range means run a paid trial or smaller vesting grant first (house rule).

## Mistakes to check

- Two decimal places on a guess.
- Old or private valuation.
- Counting the same benefit for several hires.
- Celebrity adviser with no duties.
- Salary forgotten, or overhead added twice.
- Treating a sale of shares as free because dilution "happens to everyone".

## International founders

Use local employer costs, not 1.5. Foreign equity can be taxed at grant, vest or sale; ask an adviser in the person's country.

## Output

1. Trade summary: what is given, received, required improvement.
2. Calculation with inputs and sources.
3. Sensitivity table and the belief that decides it.
4. Offer range, vesting questions, alternatives, recommendation in conditions.

## Limits

Planning math, not a valuation, offer or securities advice. Not reviewed by a lawyer or CPA. Do not present improvement as fact. For rounds use modeling-dilution.

## Sources

- [The equity equation (Paul Graham, 2007)](https://www.ycombinator.com/library/8u-the-equity-equation): formula and example
- [Startup mechanics (Kirsty Nathoo, YC CFO, 2017 examples)](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics): early grant ceiling
- [Legal and accounting basics (Kirsty Nathoo, Carolynn Levy, YC)](https://www.ycombinator.com/library/db-how-to-start-a-startup-legal-and-accounting-basics-for-startups): adviser and legal cautions
