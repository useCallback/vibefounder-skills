---
name: timing-first-product-manager
description: Produces a product-time audit, opportunity-cost estimate, hire or wait decision, role scope and owner map for product work. Use when a founder asks "should I hire a PM now", "audit my product time", "how does AI change our PM ratio", "who owns discovery, design and delivery" or "I am an engineer taking product". Not for interviewing PMs (interviewing-product-managers).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Timing the first product manager

Prevents hiring a product manager (PM, owns what to build and why) before the founder knows the customer, or far too late.

## Light path

Estimate last week's tactical product hours and name the more valuable work that was missed. If neither is real, wait four weeks and log.

## Ask

- Product-market fit evidence and who does discovery now.
- Two or three weeks of calendar data.
- Missed deals, slow hires, late decisions, with facts.
- Product complexity and team size.
- Cost of PM, engineer, designer or seller.

## Procedure

1. Confirm at least early fit. Before that, the founder owns discovery.
2. Log tactical hours (tickets, specs, coordination) plus switching cost.
3. Log missed selling, hiring, financing and strategy work.
4. Weekly cost = tactical hours + switching, valued by the best missed use. Mark estimates.
5. Score surface area 0 to 2 each (house rule): platforms, multi-step flows, data input, integrations, roles, dense screens, hierarchy, agent chat, countries.
6. Count inputs arriving from users, data, market and models.
7. Map owners: opportunity, specification, design, schedule, marketing, domain, architecture. Mark gaps and doubles.
8. Compare PM with engineer, designer, seller or stopping work.
9. If hiring, keep strategy and hand over tactics. Write the first-90-day scope.

## Decision rules

- Hire when your marginal product hour is worth less than that hour elsewhere (Mehta).
- AI may move timing from 6 to 8 engineers to 4 or 5; the old ratio was one PM per 8 to 10 (Mehta and Levey; verify).
- Five types: consumer, growth, business, platform, research; give each a primary and secondary (Deng).
- PMs add value by filling gaps in customer, market or business context (Atlassian product craft lead). At Anthropic growth, engineers own work up to two engineering weeks; PMs take larger or contested work (Amol).
- **PM or no PM:** AppLovin has no product team; Claude Code leans on engineers with taste; Atlassian and Anthropic growth use PMs. Corcos (Levels) regretted layers that stopped shipping. Branch: coordination load and surface area.
- Engineers belong in discovery. An engineer taking product must test the belief that users resemble them (Cagan).
- Never insert a go-between on customers or engineers (Deng and Cagan interviews).

## Mistakes to check

- A project manager under a PM title.
- Handing product away wholesale.
- PM committing for engineers.
- Copying Google or Apple.
- Using OpenAI's reported 30 PMs (June 2025, verify) as a ratio.

## International founders

Planned support for several countries raises surface area: languages, payments, rules and support hours. Count it.

## Output

1. Time log and weekly cost with ranges.
2. Surface-area score and input count.
3. Decision: hire, wait, other role; trigger and date.
4. Owner map and PM scope: owns, advises, does not own.

## Limits

Ratios are opinions from specific companies. Do not invent lost revenue. Next: see `interviewing-product-managers`.

## Sources

- [When to hire your first PM (Saumil Mehta)](https://review.firstround.com/when-to-hire-your-first-pm/); [30 best pieces of company building advice of 2025 (First Round)](https://review.firstround.com/the-30-best-pieces-of-company-building-advice-we-heard-in-2025/): method, counter-risk
- [Titles, Roles and Responsibilities (Cagan, 2005)](https://www.svpg.com/titles-roles-and-responsibilities/); [Moving From Engineering To Product Management (Cagan, 2008)](https://www.svpg.com/moving-from-engineering-to-product-management/); [The Best Product Management Model (Cagan, 2008)](https://www.svpg.com/the-best-product-management-model/); [What Makes a Great CTO (Cagan, Chuck Geiger, 2008)](https://www.svpg.com/what-makes-a-great-cto/): functions, engineers in product
- [From ChatGPT to Instagram to Uber (Peter Deng)](https://www.youtube.com/watch?v=8TpakBfsmcQ); [The nature of product (Marty Cagan, SVPG)](https://www.youtube.com/watch?v=h-KVGHoQ_98): types, no go-betweens
- [Why everyone becoming a builder isn't working (Atlassian product craft lead)](https://www.youtube.com/watch?v=hRtmV1mCBSE); [Head of Growth (Anthropic): Anthropic is automating its own growth (Amol)](https://www.youtube.com/watch?v=k-H4nsOTuxU); [How Anthropic's product team moves faster than anyone else (Cat Wu)](https://www.youtube.com/watch?v=PplmzlgE0kg); [AppLovin CEO interview](https://www.youtube.com/watch?v=dlPCz8Jwypw): differing models
