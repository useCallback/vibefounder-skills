---
name: modeling-runway
description: Calculates burn, runway and whether a startup reaches profitability on its remaining cash (default alive or default dead), the growth or cost level that flips the answer, and dates to start raising or cutting, using a step-by-step calculation. Use when a founder shares cash, revenue and costs, asks "how long does our money last", "are we default alive", whether to hire, when to raise, or how currency moves affect a non-US team paid from USD. Not for bookkeeping, or for emergency plans (surviving-cash-crunches).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Modeling runway

The core question: with expenses constant and growth as measured, does cash last until profit? Many founders have never checked. Graham says about half of those he asks do not know.

## Light path

Runway = cash ÷ net burn (costs minus revenue). $150K cash, $25K out, $10K in: $15K burn, 10 months. Dividing burn by cash, as one popular post prints it, is backwards. Stop there.

## Ask

- Cash actually in the bank; last 3 to 6 months of revenue and expenses from statements.
- Gross margin; monthly growth **from those months**, not a target.
- Committed hires; months a raise would realistically take.
- Share of costs in another currency.

Treat as not cash: signed but unfunded SAFEs, unpaid invoices, vendor credits. Count model/API or cloud usage covered by credits as a real cost.

## Procedure

1. Compute growth from history. With fewer than three months, use zero as the base case. Average lumpy burn over three or four months.
2. Collect the inputs listed in `references/calculation.md`.
3. Work every step in `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Reconcile net burn with the actual monthly fall in the bank balance. If off by more than 10%, find the cause before advising.
5. Read `to_reach_default_alive`: the growth needed at today's costs, and the highest monthly cost that works at today's growth. Null means that lever alone is not enough.
6. For each planned hire, rerun with the full cost (salary × 1.25 to 1.5 in the US, per Nathoo; use local rates).
7. Write the dependency as one plain sentence, for example: "Default dead; survival needs an investor by May."
8. Write plan B with exact actions and the date it starts.
9. Recompute every 30 to 60 days; weekly look at the bank, daily when tight.

Checkpoint: lowest cash is measured at month ends; warn about mid-month payroll.

## Decision rules

- **Default alive in the zero-growth case:** choose what to build next.
- **Alive only as stated:** survival depends on growth continuing. Name the growth rate that breaks it (the minimum growth in the output).
- **Default dead:** plan A and a plan B that needs no investor, plus the date plan B starts. Hope of funding is not a plan.
- Dead, slow growth and little time together is the most dangerous state: go to `surviving-cash-crunches`.
- Start asking early; Graham asks after eight or nine months of operation.
- Before product-market fit, money mainly buys time. Hiring too early is a frequent cause of failure, and rarely fixes a product that is only moderately wanted. Airbnb waited four months after YC to hire its first employee.
- Two practical controls: monthly investor updates with revenue, net burn and runway at the top; and moving part of the cash to a second account.

When to test the market, by source and condition:

| Cash left | View |
|---|---|
| 12 to 14 months | House rule: test here, so a failed first attempt still leaves time |
| About 12 | Choose raise or profit (Nathoo); under 12 sends a poor signal at growth stage (a16z) |
| 6 | A three-month raise leaves no repair time (Nathoo) |
| 24+ | Plan for this in a volatile market (a16z, 2020) |

- Revenue growing above about 5x a year makes investor interest likelier, never certain (Graham).
- **Spend or save?** Graham: overhiring kills. Stripe Atlas and a16z describe funded SaaS burning on purpose. Burn on purpose only with proven unit economics, repeatable acquisition, and obtainable money.
- **Who sees the date?** Lemkin shares the zero-cash date with everyone and keeps a more conservative private one. Do the same; label both.

## Mistakes to check for

- Gross burn used as net burn.
- Expected collections counted as cash.
- Assuming constant acquisition cost, or hiding it in unpaid founder labour.
- Runway as a trophy.
- The model assumes flat expenses; add known hires before trusting it.

## International founders

Costs in local currency with USD cash: set `fx_expense_share` and `fx_shock`. Use local payroll cost, and local rules on unpaid wages if the date is near.

## Output

Net burn, simple runway, case table, the growth and cost that flip the answer, decision dates, the one assumption that matters most, and a two-line plan A/plan B. Show the date the data was taken.

## Stop and limits

Unpaid payroll or tax, or a date inside three months: use `surviving-cash-crunches` and advise counsel. Results past 120 months are not modeled. Not reviewed by a CPA.

## Sources

- [Default Alive or Default Dead](https://www.ycombinator.com/library/95-default-alive-or-default-dead), Paul Graham: the test, plan B, overhiring
- [The Right and Wrong Way to Spend Money](https://www.ycombinator.com/library/M9-the-right-and-wrong-way-to-spend-money-at-your-startup), YC partners: spending and two accounts
- [Key Startup Metrics](https://www.ycombinator.com/library/KR-key-startup-metrics), Tom Blomfield, YC: net burn and runway
- [Managing Startup Finances](https://www.youtube.com/watch?v=LBC16jhiwak), Kirsty Nathoo, YC: bank checks, loaded cost, 12 and 6 month marks
- [Knowing Your Zero Cash Date](https://www.saastr.com/knowing-and-sharing-your-zero-cash-date/), Jason Lemkin and [SaaStr posts](https://www.saastr.com/feed/), Jason Lemkin: zero-cash date, rolling forecast
- [Focusing on Efficient Growth](https://a16z.com/saas-businesses-weather-hard-times-by-focusing-on-efficient-growth/), Shen and Tan, a16z 2020: 24-month plan and signal (a16z)
- [8 Cash Flow Problems](https://www.techstars.com/blog/founder-advice/8-most-common-startup-cash-flow-problems-and-how-to-solve-them), Brex (vendor): failure share (verify)
