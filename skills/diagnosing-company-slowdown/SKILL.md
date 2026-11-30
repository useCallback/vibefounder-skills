---
name: diagnosing-company-slowdown
description: Finds why a growing team became slow by measuring focus time, learning cycles and complexity, then produces a removal list, small teams with leads and a staged date plan. Use when a founder says "why does everything take longer now", "why did shipping slow after 30 people", "take this date apart", "price the complexity of a second product", or "create a toil backlog". Not for deciding hiring numbers or technical debt share (planning-engineering-capacity).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Diagnosing a company slowdown

Pressure is the usual answer to slowness. The cause is more often added products, exceptions, meetings and unseen dependencies. Diagnose before pushing.

## Light path

Ask for the last change that reached customers. Draw the path from request to customer learning with days per step. Remove or move the longest step that nobody can justify.

## Ask

- Team size now and when it felt fast.
- Products, plans, settings, approval steps, recurring meetings, customer exceptions.
- Two or three recent deliveries with dates for each step.
- Any date that matters, and why that date.

Use interviews and calendars, not impressions. Keep staff comments private.

## Procedure

1. Interview five to eight people who do the work. Ask what slows them, not who.
2. Measure focus time: share of hours in blocks of two or more (house definition) without meetings.
3. Map one learning loop: request, build, release, customer reaction. Count days.
4. For each step, ask why it exists and what could ship earlier or after launch.
5. Build the complexity register: products x segments x plans, settings, layers, meetings, exceptions.
6. For any planned addition, estimate three costs: building, upkeep, and the split it causes in every hire, campaign, report and priority.
7. Ask what will be removed in exchange.
8. Write a toil backlog: repeated manual work, frequency, minutes, owner.
9. Form small outcome teams, each with one clear lead. Connect each layer to customers.
10. Take the date apart: list its assumptions, cut scope in stages, shorten lead time step by step.
11. Replace slogans with one system constraint. Date a review for every exception (house rule).

## Decision rules

- **Parikh's five parts:** the team, direction at the right level, weekly rhythm, less toil, culture. Check which is missing.
- **Blocked for more than 24 hours:** it goes up a level (Parikh).
- **Debate with experts:** six to eight senior individual contributors, without managers (Parikh). Management and expert tracks stay parallel.
- **One in, one out** for settings and controls: rough, but better than no limit (Shah).
- **Simplest rule first.** Extend until it breaks. All-or-nothing rules can be cheaper than graded ones early. HubSpot assigned seats by lottery and paid everyone, founders included, the same for roughly the first year (Shah; one company).
- **Phases:** first avoid dying, then avoid stagnating, then fight complexity (Shah). Do not begin with the third.
- **Autonomy:** a confident expert may act without asking (Lovable's CEO to a designer; interview teaser only, thin evidence).

| Finding | Likely response |
|---|---|
| Low focus time | Move or cancel meetings before adding people |
| Waiting on another team | Give the team its own part, or sit the owners together |
| Many exceptions | Remove, price, or make one standard |
| Infrastructure team never meets users | Put them on calls |
| Clear path, too few hands | `planning-engineering-capacity` |

Disagreements: adding people against small teams. Stripe grew engineers more slowly than users on purpose. And simplicity for a customer can require breadth inside the company; do not cut what makes the user's life simple.

## Mistakes to check for

- Counting only build weeks for a new product.
- Strategy so abstract, or so many dictated goals, that nobody can act.
- Edicts that give a one-time burst.
- Learned helplessness: people no longer report blocks.
- Dependencies that produce politics, then blamed on personalities (Chesky).
- Speed pursued where safety or legal checks are the product.
- Company growth read as slowness when customers needed the added care.

Example: Facebook went from daily releases to three a day to almost continuous, in steps. Parikh worked on efficiency there after living through Akamai's crash.

## Output

1. Learning loop with days, before and target.
2. Focus-time baseline.

| Complexity item | Added when | Yearly cost (build, upkeep, split) | Remove / keep / review date |
|---|---|---|---|

3. Top three causes with evidence, and what is still unknown.
4. Toil backlog.
5. Staged date plan with the assumption behind each stage.

## Stop / limits

Do not name individuals as the cause from complaints. Privacy rules for staff interviews and surveys vary; verify locally. Draft only. Related: `preparing-for-headcount-growth`, `running-one-roadmap`, `sampling-ground-truth`.

## Sources

- [Jay Parikh](https://review.firstround.com/the-fastest-way-to-learn-is-to-run-two-competing-bets-jay-parikh-evp-coreai-microsoft/), Microsoft, ex-Facebook: diagnosis, five parts, staged speed.
- [Zigging vs. zagging](https://www.youtube.com/watch?v=dpw9Ue1HU48), Dharmesh Shah, HubSpot: complexity cost, simple rules. [Chesky](https://www.youtube.com/watch?v=4ef0juAMqoE): dependencies. Auto-captions; verify.
- [Scaling engineering](https://stripe.com/guides/atlas/scaling-eng), Stripe. [At Lovable](https://review.firstround.com/at-lovable-the-execution-clock-ticks-fast/), Nad Chishtie.
