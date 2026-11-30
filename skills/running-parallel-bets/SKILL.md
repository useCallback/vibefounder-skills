---
name: running-parallel-bets
description: Plans two or more competing bets or cheap experiments at once, with small teams, kill dates, a probability check, and protection for a second product inside a working company. Use when a founder says "we keep arguing A versus B", "plan four cheap experiments", "how many shots give a 90% chance of one hit", "how do we start product two", or "the core team kills our experiment". Not for choosing one bet from many (ranking-bets) or A/B testing a web page.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Running parallel bets

Some debates cannot be settled by talking. If learning is cheap, running both options can be faster than arguing; without limits, it just spreads a small team thin.

## Light path

Ask what each side expects to see in 30 days and what each test costs. If both are affordable, set one lead and one kill rule per test. If not, say so and use `ranking-bets`.

## Ask

- The options and the large change each aims for.
- Cost, people and time to learn from each.
- Cash and the capacity already committed.
- Does a product with paying customers exist today?
- What the options share: a channel, a platform, an assumption.

## Procedure

1. State the step change wanted. Improvements of 10-30% are ordinary work, not bets (Parikh).
2. Check if the team is only improving locally.
3. Estimate the cost of learning. If debate is stuck and cost is affordable, run both.
4. One small team and one lead per bet. Write a one-page brief: hypothesis, evidence wanted, budget, stop rule.
5. With `references/calculation.md`, calculate the chance with N tests, or the tests needed for a target such as 0.9. Read both results: independent and fully linked.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. Track objective progress weekly.
7. At one to two months, kill, blend, or continue. Collect the learning from the killed ones.
8. Add people only to the strongest. Compare bets by months since launch, not by calendar date.

**A second product inside a working company:**

9. Write two to four views of the future with probabilities. Assign resources by probability.
10. Ring-fence a team the core cannot raid, with separate goals, separate technology where needed, and a finance person able to handle early numbers.
11. Shelter it from meetings and existing customers' requests. Review: graduate, keep or stop.

## Decision rules

| Condition | Rule | Who |
|---|---|---|
| Real uncertainty, affordable | Two months in parallel beats four in sequence | Parikh |
| Portfolio expectation | Of five, about two take off, one middling, two fail | Parikh (his example) |
| Software bet longer than a year | Hard to justify now; physical infrastructure still takes long | Parikh |
| Working core | Ring-fence about 10% | Payne, ex-DoorDash |
| Working core, high change | 20-30% on large bets, more now | Jolly, Xero |
| Large company launching lines | About 10 people, 12-18 months, 2-3M pounds per bet | Storonsky, Revolut (one company) |
| Launch vote by experienced launchers | All yes, go; all no, stop; split, go | Storonsky |
| After launch | Top 30-40% may gain a team; middling keep one | Storonsky |

Revolut's reported record: 27 launched in about three years, about five big wins, five or six failures. An example, not a benchmark.

Disagreements:

- **Parallel or focused?** Variance kept one hypothesis throughout; Alex kept the vision and changed the route. A team that cannot staff two leads should focus (house rule).
- **Many independent bets or one direction?** Storonsky runs over 20 semi-independent ones; Chesky wants one plan. Separable products favour the first, one connected experience the second (see `running-one-roadmap`).
- **10% or 30%?** Depends on how fast the core market is changing. Neither figure applies before a core exists.

## Mistakes to check for

- Tests that share one cause of failure counted as independent.
- Bets that vanish for years without review.
- Framing it as "small thing against main thing". By then the argument is already lost (Payne).
- "Go innovate" with no hypothesis; or a hundred hypotheses.
- Overspending on an unlikely future.
- New lines that fill the interface with clutter, or depend on partners nobody counted. Revolut's salary advance needed employers and payroll too.
- The founder's instinct as the only vote; Storonsky rates his own as poor.
- Xero's chat-only accounting failed because users needed structure and an audit trail. Test the form, not only the idea.

## Output

1. Verdict: parallel, sequence, or one only, with the reason.
2. One brief per bet: hypothesis, lead, budget, weekly measure, kill date, merge option.
3. Probability check with the shared risks named.
4. Review calendar.
5. For product two: views of the future, ring-fence rules, graduation test.

## Stop / limits

Stop if the combined worst-case cost threatens payroll; use `modeling-runway`. Staff moves need local employment rules; not reviewed by a lawyer or CPA.

## Sources

- [Two competing bets](https://review.firstround.com/the-fastest-way-to-learn-is-to-run-two-competing-bets-jay-parikh-evp-coreai-microsoft/), Jay Parikh, Microsoft.
- [Christopher Payne](https://review.firstround.com/scaling-doordash-to-market-dominance-christopher-payne-former-coo-doordash/), ex-DoorDash COO. [Diya Jolly](https://review.firstround.com/why-great-product-leaders-should-stop-obsessing-over-the-roadmap-diya-jolly-cpo-cto-of-xero/), Xero.
- [1,000 Simultaneous Experiments](https://nfx.com/post/next-mental-state-for-founders), NFX: at-least-one probability. It argues seed teams could go from 5-10 experiments to 50-100; opinion.
- [Revolut founder](https://www.youtube.com/watch?v=IXubBqd8uXs), Nik Storonsky (auto-captions; verify).
- [Alex](https://www.ycombinator.com/library/d4-alex-your-ai-recruiting-partner), [Variance](https://www.ycombinator.com/library/bo-this-startup-catches-fraud-at-scale), [Datadog](https://www.ycombinator.com/library/au-what-top-ai-labs-are-really-doing-with-observability), [Chesky](https://www.youtube.com/watch?v=4ef0juAMqoE): contrast.
