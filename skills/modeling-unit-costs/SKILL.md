---
name: modeling-unit-costs
description: Builds a per-unit cost sheet with owners, gross margin, the dominant costs, supplier asks and a low-volume cash check, for physical goods, marketplaces and AI-enabled services. Use when a founder asks "can I make this for a $250 price", "unit economics for our AI law firm", "when do we reach 50% margin", "is this pilot price a trap" or "will low margins force us to keep raising". Not for software usage plans (choosing-ai-pricing) or acquisition cost (testing-growth-channels).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Modeling unit costs

Round placeholders hide the one cost that decides the business, and human work hides in the wrong line. List every step with a measured cost or a quote.

## Light path

Price, three largest costs, minutes of human work: compute margin with `references/calculation.md` and name the largest line. Say what is missing. Stop.

## Ask

- What exactly is one unit: a kit, a trip, a closed case? What result counts as accepted?
- Price the buyer would pay, and how you know.
- Every input and step, with cost and source: invoice, quote, or guess.
- Human minutes per unit, including founders and rework. Real hourly cost.
- Failure, refund, return and billing cost.
- Fixed monthly cost, expected low volume, cash.

## Procedure

1. Set the buyer's price target first.
2. List every step. No line called "other".
3. Mark each cost as measured, quoted or guessed. Aim for zero guesses in the top three.
4. Calculate with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Look at the ranked lines. Work on the top one only.
6. For suppliers ask for: volume price, a second source, seller's slow period, prepayment, unbundling of buffers you do not need. Prepare your alternative first; alternatives change bargaining.
7. Add selling cost, billing and failures. Paying for error handling can be cheaper than buying perfect parts.
8. Ask what the incumbent's margin pays for. You may need it too.
9. Model low volume. Trace: margin, cash need, next raise.
10. Re-run monthly. Give each cost line a number, trend and owner.

## Branch: AI-enabled service

1. Split cost: model, hosting, people in the loop with rework.
2. Record units per reviewer hour and how much results vary.
3. Track gross profit, operating cost and operating income monthly.
4. Forecast from dated automation milestones, not from hope.
5. Leverage = revenue growth ÷ growth in human hours. Near 1 means you are a staffed service.
6. Flag every pilot at zero or negative margin with a learning goal and an end date.

Benchmarks from Charlie Warren (YC, verify): traditional services reach about 30% margin; aim for about 50% or more. Operating income is judged earlier than founders expect. Uneven early revenue is fine.

## Branch: operations-heavy or asset-heavy

1. Count fixed and per-transaction operations: leases, transport, cleaning, people.
2. Model low use of the assets.
3. Set a payroll alert date: enough cash to decide before the last pay cycle (house rule).
4. Decide: remove assets, reprice, or stop.

FlightCar (Rujul Zaparde): 17 airport sites, about 80 firms pitched for a Series A with one yes, at two weeks of cash. Low margin raised the need for capital while lowering the ability to raise it.

## Decision rules

- Price needed at target margin = unit cost ÷ (1 − margin).
- **Lose money early?** Bob McGrew accepts losses per account if value rises and work falls. Warren warns against getting used to negative pilots. Condition: a dated trend line that shows hours per unit falling.
- **Is manual work a problem?** Temporary learning (Airbnb's early hand work) is fine; structural cost (FlightCar) is not. Test: would this work remain at 100 times the volume?
- **Does low cost win?** Othman Laraki (Color) cut cost from first principles with a target under a $300 blender, and then found that access, not test cost, controlled the business. Check who controls access before optimising.
- A very low launch price can anchor the market permanently.

## Mistakes to check for

- Founder or review labour placed in overhead.
- Rework ignored.
- Cost at full use of assets.
- Revenue growing one-for-one with staff.
- Supplier quote at a volume you will not reach.
- Credits counted as zero cost.
- Breakeven volume above the number of customers you can list.

## International

Add customs, freight, returns, currency and minimum orders for imported parts; get landed quotes. Labour cost and employment type differ by country. Landed cost and duty are questions for a broker or accountant.

## Output

1. Unit definition and acceptance rule.
2. Cost table: line, amount, source type, owner, trend.
3. Margin today, price needed, breakeven volume.
4. Supplier ask list with your alternative.
5. Low, base, high months and days of cash.
6. Go, redesign, or stop rule with a date.

## Stop

If more than one of the top three lines is a guess, give the measurement plan and not a verdict. If a payroll date is at risk, say it first; wage duties need a lawyer. Not reviewed by a lawyer or CPA. For total runway use modeling-runway.

## Sources

- [Learn a market by building](https://review.firstround.com/to-learn-a-new-market-start-by-building-your-product/), Othman Laraki, Color: cost exercise and caveat.
- [AI-native services](https://www.ycombinator.com/library/Rk-how-to-build-an-ai-native-services-company), Charlie Warren: service accounts.
- [FDE playbook](https://www.ycombinator.com/library/Mt-the-fde-playbook-for-ai-startups-with-bob-mcgrew), Bob McGrew: loss to profit per account.
- [Two-time founder](https://www.ycombinator.com/library/M1-building-a-2-billion-saas-company-lessons-from-a-two-time-founder), Rujul Zaparde: FlightCar.
