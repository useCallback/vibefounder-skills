---
name: planning-sales-capacity
description: Builds a bottom-up sales forecast with ramp, attrition and managers, or checks a top-down market claim, and shows the unsupported gap and hiring triggers. Use when a founder asks can 12 reps hit this number, set quota and manager plan, check our 1 percent of the market slide, how many will we sell in month six. Not for judging single deals (inspecting-sales-forecasts) or pay plans.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Planning sales capacity

Targets taken from a valuation or a market share do not sell anything. Compute what the people and channels can really produce.

## Light path

**Before any sellers:** reach x conversion x units x price per month. Compare with the top-down claim; a gap of 10 times or more is an error to explain (Kawasaki's example: 1.5M cans of pet food a day claimed against about 20,000 a month).

## Ask

- Observed new contract value per fully ramped seller (with sample size), sales cycle, start dates, known leavers.
- Attrition, seller-to-manager span, target and who set it.
- If no seller is ramped yet, say so and use founder results as an upper limit.

## Procedure

1. Define ramped: the first quarter at full output, not the first deal.
2. Set ramp at least as long as the sales cycle.
3. Calculate with `references/calculation.md`, month by month.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Read capacity, unsupported gap, managers, warnings. Compare with the "no ramp or attrition" number to show the illusion.
5. Run three cases: own data; productivity lower by 25%; hires two months late (house rule).
6. Check lead supply: can marketing and outbound feed these sellers? Volume math in `finding-first-customers`.
7. Set quota by comparing the cost of too low and too high.
8. Add managers, second line, enablement (training) before the team grows.
9. Write hiring triggers and a date to reforecast each quarter.

Checkpoint: label the gap "unsupported" in any board material. Do not spread it over reps.

## Decision rules

- **Quota.** Too low overpays for a year; too high drives out the best people (Peets, Degnan).
- **Yardstick:** quota of three times on-target pay was the older rule and may be rising. Lemkin cites a $3-5M per-seller target against $300-500k formerly at similar firms: one company.
- **Hire faster** if sellers onboard and pass $1.5M within six months; $3-4M each may mean missed demand (Degnan; high-growth enterprise).
- **Span:** six sellers per manager while scaling, 8-9 when mostly ramped. Aim for three ramped of five.
- **Attrition:** plan about 25% total, including promotions, and about 10% low performers. Their practice; use your history.
- **Enablement** before 10-15 sellers become 50.
- **Change of plan mid-year:** see the dispute in `designing-sales-comp`.
- **External commitment.** Kawasaki: tell investors a number you are about 80% sure to beat.
- **Scale before demand?** Kawasaki never saw a firm die from scaling too slowly. Rusenko (a YC talk): scale hard after fit. Separator: proof of fit. Tie hiring to booked sales until then.

## Mistakes to check for

- Working backwards from valuation.
- "We are an AI company" as evidence for quota.
- Six new sellers under one manager.
- Shrinking territories too quickly.
- Buying support and infrastructure before demand.
- Counting first deal as ramped.
- One percent of a market: both hard and unambitious (Kawasaki).

## Examples

100 fully ramped sellers x $2M supports $200M. Snowflake went from about 100 to 300 sellers in a year.

## International founders

Use local notice and dismissal rules in start and end dates: verify. Do not copy pressure to resign described in some interviews.

## Output

1. Inputs with source and sample size. 2. Month table: reps, ramped, capacity. 3. Capacity, target, unsupported gap in three cases. 4. Manager and enablement plan. 5. Quota proposal and risk both ways. 6. Hiring triggers. 7. Top-down versus bottom-up table and the first assumption to test.

## Stop

- A plan, not financial advice; investor forecasts need finance and counsel review.
- Employment actions need local legal advice. Draft only.

## Sources

- [Chad Peets and Chris Degnan (they sell team-building services)](https://www.youtube.com/watch?v=vRPBhik_AXU) - ramp, span, attrition, quota
- [Jeanne DeWitt Grosser, Vercel COO (promotes Vercel)](https://www.youtube.com/watch?v=RmnWHz8HD74) - plan rigidity; [Jason Lemkin, SaaStr](https://www.youtube.com/watch?v=I-R1bc1rlFs) - per-seller target example
- [Guy Kawasaki](https://www.youtube.com/watch?v=IBt_z2ZZSLI) - bottom-up check, investor number, scaling caution
