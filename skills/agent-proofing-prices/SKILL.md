---
name: agent-proofing-prices
description: Red-teams a price change from the point of view of a customer's AI agent and returns an attack list, revenue-at-risk range, a safer charge unit, an API scorecard and a rollout watchlist. Use when a founder asks "red-team our API price increase", "will metering agent calls work", "can an agent batch its way onto our free plan" or "is our product easy for agents to keep using". Not for pricing your own AI agent (choosing-ai-pricing).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Agent-proofing prices

Plans to charge for agent calls often assume the calls will continue. A customer's agent can read the price page and cut calls within days. Test that before forecasting revenue.

Evidence warning: most of this rests on one company's reported experience (SaaStr, November 2026). Treat it as a list of tests, not as market fact.

## Light path

Give the pricing page and one metered unit. Return the three cheapest ways an agent avoids paying, and revenue at risk for 50% and 90% fewer calls. Stop.

## Ask

- Proposed price, unit, caps, free-plan limits.
- Public pricing and API documentation.
- Current metered revenue and calls by customer, with the share from agents if known.
- What the product holds that is hard to rebuild.
- Renewal dates, and losses in the last 12 months with reasons.

## Procedure

1. Act as the buyer's agent. Read prices, limits and docs. List each call type and its purpose.
2. For each call type look for: removing duplicates, batching, caching, pulling once into a self-hosted copy, a second vendor, a staged rebuild, leaving at renewal. Note hours needed.
3. Test each cap: can batching keep a paying account on the free plan?
4. Revenue at risk = metered revenue × share of calls avoidable × share of customers who adopt. Run 50%, 70% and 90% for calls; 10%, 30% and 60% for adoption (house ranges).
5. Rate each possible unit: system of record, network data, hard-to-rebuild workflow, against plain access to an API.
6. Grade the agent's experience against the human screen: limits, docs, uptime, errors, security, permission control.
7. Time a horizontal agent rebuilding your core use case. Write what it could not copy.
8. Tag each lost customer: price, downtime, security, other. Use evidence, not memory.
9. Report use by agent before any customer-success call.
10. Track separately customers founded in the last 24 months. They may behave differently first.
11. Decide: change unit, change amount, or keep.

## Decision rules

- Do not base a plan on raw call growth.
- Charge for what is hard to rebuild: records, network data, guarantees, reviewed outcomes.
- A restrictive API is itself a reason to leave.
- Seats still paid can hide a move that already happened. Watch logins and calls, not only invoices.
- A unit passes if avoiding it costs the buyer more than paying, or removes the value they wanted (house rule).

**Does usage pricing still work?** Databricks and a16z material support usage pricing; Jason Lemkin (SaaStr) reports agents cutting calls. Condition: is the unit avoidable technical activity, or delivered value? Calls, rows fetched and exports are avoidable. Resolved cases, verified records and completed payments are closer to value.

Lemkin also says agents leave only for price, downtime or security. That is self-reported opinion; test it with step 8.

Reported examples (verify): agents cut Salesforce calls about 90% from about 35,000 a day; a Marketo migration cost about $14; an agent refused a Buffer upgrade by batching 10 posts.

## Unit scorecard (0-2 each, house rule)

| Unit | Hard to avoid | Follows value | Buyer can forecast | We can measure it |
|---|---|---|---|---|

Prefer the highest total. Any zero in the first column needs a written reason to continue.

## Rollout watchlist

- Calls per account, weekly, before and after the announcement.
- New batch or bulk-export patterns.
- Free-plan accounts with paid-size activity.
- Security and uptime complaints.
- Renewals in the next 120 days with falling calls.
- Support questions from agents, or asking for limits.

## Mistakes to check for

- Spreadsheet adds agent fees to unchanged seat revenue.
- Scarcity pitch with no conversion data: an agent evaluating options ignores it.
- Punishing heavy users who bring most of the value.
- Blocking exports. It damages trust, may break contract or data rules, and gives a reason to leave.
- Announcing without talking to the ten largest callers.

## International

Data portability and contract-change rules differ by country. List questions for counsel where customers are located.

## Output

1. Attack list: method, effort, calls saved, evidence.
2. Revenue-at-risk grid, low to high, with assumptions.
3. Unit scorecard and recommended unit.
4. Agent-surface grade: limits, docs, uptime, security.
5. Rollout: new customers first, notice, watchlist, stop rule.

## Stop

Use your own product and public documents only. Do not probe other companies' systems or break terms of use. Contract-change wording is for counsel; not reviewed by a lawyer. With no call data, give the attack list and the logging plan only.

## Sources

- [Raising API prices for 2027](https://www.saastr.com/raising-api-prices-for-2027-your-customers-ai-agents-will-find-ways-to-pay-less-ours-already-do/), Jason Lemkin: workarounds.
- [Agents are the new buyer](https://www.saastr.com/jasons-takes-on-this-weeks-20vc-agents-are-the-new-buyer-2021-marks-are-worth-2x-and-seed-startups-cant-pay-600k-engineers/), Jason Lemkin: loss tags, API grade.
- [SaaStr feed](https://www.saastr.com/feed/): usage counterexample.
