---
name: replanning-for-downturns
description: Replans a company when valuations or budgets fall, with target ARR to regain the last price, burn multiple, three scenarios, sales and retention actions, using a step-by-step calculation. Use when a founder asks "what ARR gets us back to our last valuation", "build base, best and worst plans", "our customers froze budgets", "what is our burn multiple", or "is the market recovering, do we spend". Not for emergency cash (surviving-cash-crunches) or raising now (raising-in-hard-markets).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Replanning for downturns

Teams keep the old plan and the old valuation while the market changes. The arithmetic shows how far the business is from its last price.

## Light path

Target ARR (yearly recurring revenue) = last valuation ÷ today's multiple. $2B ÷ 15 = about $133M. Burn multiple = net burn ÷ net new ARR; $40M for $10M is 4x. Report and stop.

## Ask

- Last valuation, ARR, growth, margin, cash, net burn and new ARR for the same past period.
- Current comparable multiples with date and source. Run several.
- Customer segments, churn, renewals, late payers.
- Preferences above common (`explaining-term-sheets`).

## Procedure

1. Collect the multiple change; add a premium only for evidence of growth or efficiency.
2. Work the steps in `references/calculation.md` for low, base, high multiples.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. Compare required growth with the last three months. If far apart, the old price is not a plan.
4. Aim to reach the target with 12 months of cash left (a16z).
5. Write base (80% confidence), best and worst plans, each with a trigger number and an action.
6. Customers: ask about budget and new signers; sort projects; protect retention.
7. Sales: reset quotas, send best leads to best sellers, CEO joins calls.
8. Offers: trade small discounts for upfront cash or longer terms; give services or terms before price.
9. Cut once and deeply if needed. Review monthly; keep a rolling four-quarter view.

Checkpoint: each scenario names the number that triggers it and who acts.

## Decision rules

- Rule of 40 = growth rate + profit margin. A later-stage check; weak meaning before steady revenue.
- Payback: at most about 12 months, and shorten it (a16z).
- Runway: 24 months or more in a volatile market (a16z, 2020).
- SMB churn can double; per-seat plans shrink.
- Okta aimed for about 90% quota delivery in one shock (2020).
- Lemkin: for slow 2021-vintage companies, model a 2x revenue value against preferences. His opinion.
- Private prices lag public ones by six months or more.
- Avoid exclusive partner deals made in fear.

**Upturn signs?** Currier (NFX, 2023; NFX gains when founders raise) suggests readying capital, testing channels others left, and hiring unhappy great people. Younis warns large raises inflate pay and weaken discipline. Test channels by cost, stay frugal, and do not expect customers to spend as before.

## Mistakes to check for

- Using the old multiple.
- Deep discounts that reset the price forever.
- Several small layoffs.
- Same quotas as before.
- Reading region results without checking sales channel.
- Quoting 2020 to 2023 figures as today's.
- Believing "each action adds 20%" claims without proof.

## International founders

Channel mix may explain European or Latin American results more than geography does. Add FX cases with `modeling-runway`.

## Output

Target table by multiple, burn multiple, required growth, scenario table with triggers, retention and collection list, sales reset, dates. Mark all market numbers "verify".

## Stop and limits

Layoffs and insolvency: counsel. Discount and contract changes: counsel review. The target ARR is arithmetic, not a valuation. Not reviewed by a lawyer or CPA.

## Sources

- [A Framework for Navigating Down Markets](https://a16z.com/a-framework-for-navigating-down-markets/), Kahl and George, a16z 2022: framework and target math
- [Focusing on Efficient Growth](https://a16z.com/saas-businesses-weather-hard-times-by-focusing-on-efficient-growth/), Shen and Tan, a16z 2020: retention and costs (2020)
- [2021 Marks and the 2x Case](https://www.saastr.com/jasons-takes-on-this-weeks-20vc-agents-are-the-new-buyer-2021-marks-are-worth-2x-and-seed-startups-cant-pay-600k-engineers/), Jason Lemkin: 2x view
- [5 Things to Do When You Don't Know What to Do](https://www.saastr.com/5-things-to-do-when-you-dont-know-what-to-do/), SaaStr: customer visits, revenue claims (unsupported)
- [How to Prepare for an Upturn](https://nfx.com/post/how-to-prepare-for-an-upturn), James Currier, NFX (2023) and [Early-Stage Compensation](https://review.firstround.com/what-early-stage-founders-should-know-about-comp-the-rules-to-break-and-a-few-you-should-actually-follow/), Qasar Younis, Applied Intuition: upturn views
- [The 16 Commandments of Raising Equity in a Challenging Market](https://a16z.com/the-16-commandments-of-raising-equity-in-a-challenging-market/), a16z Capital Network, 2023: burn multiple, Rule of 40
