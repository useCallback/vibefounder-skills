---
name: deciding-to-found
description: Helps a person decide to start a company, join one or wait, with a motive check, a table of real and bogus reasons, a worst case, an expected-value comparison and what evidence would change the choice. Use when someone asks "should I quit to start up or join a growth company", "I'm a student, start now", "sort my reasons for not starting", "founder payout vs employee 100" or "can I afford a year without salary". Includes calculation steps. Not for leaving big tech with unvested stock (leaving-big-tech-to-found).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Deciding to found

People compare a founder's best case with an employee's average, or let a vague fear decide. Separate motives, worst case and money.

## Light path

Ask for the worst case: a year with little or no salary. Can you live with it, and what would you have learned? Then ask for one passionate user of something you made. Give the next step, not a verdict.

## Ask

- Motive in the person's words. Age, family duties, debts, savings, visa.
- Co-founder, idea, users, side projects.
- The actual offer or role to compare: salary, equity, stage.
- Their own probabilities. Never supply them as facts.

## Procedure

1. Name the motive: glamour, being boss, flexibility, money or impact, cannot not do it. Test each against reality (Moskovitz).
2. List reasons against starting. Map them to Graham's list: age, inexperience, determination, smarts, business knowledge, co-founder, idea, room for more startups, family, wealth, commitment, structure, uncertainty, not knowing what jobs are, parents, default. Mark real or bogus **for this person**.
3. Write the worst case, plus what you would learn and earn from it. Ask about regret, and whether recovery without a big exit would be acceptable (Lin).
4. Compute 12 months of costs minus savings and flexible income.
5. Follow [references/calculation.md](references/calculation.md) with low, middle and high guesses. Read break-even probability and the chance of no outcome.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. Ask: is this a company, or a feature of someone else's product? Are you the right person? What life goals come first?
7. Ship a side project with someone you like. Look for one passionate user.
8. Decide: start, join, or wait until a named date and event.

**Checkpoint:** would the answer change if equity were worth zero on both sides? If yes, money is the motive; check step 5 again.

## Decision rules

- Real reasons for many people: family, no co-founder, need for structure, not ready for years of commitment (Graham).
- Resilience and lasting interest matter more than starting motivation; confidence is a poor proxy (Taggar).
- If the worst case is unbearable, anxiety will sabotage the work.
- A great co-founder who wants to start is itself a reason.
- Moskovitz's illustrations, dated: founder about 10% at exit; employee 100 about 10 bps (0.10%); later about 5 bps. He cited about 1% of seed-funded companies reaching six rounds (CB Insights; verify).
- Horizon: about ten years if it works, about five if not.
- Do not apply to YC if you plan six months, want no venture money, or have no technology (Caldwell).

**Disagreements, kept apart**

| Question | Views | Branch |
|---|---|---|
| Found or join | Graham (2005), Tan: the young should take more risk. Moskovitz: joining is often better | Duties, a compulsion-level idea, evidence about the specific company |
| Students | Graham 2006 and 2014: not in college. Graham 2007: right after | Do you have an idea you would drop out for, and a way back? |
| Burn the boats | Vummadi: yes. Petersen: flexible side income so you cannot die. YC: undivided teams beat equal hedgers | Personal downside and funding model |

Tan and YC partners fund founders; Moskovitz hires employees. All have an interest.

## Mistakes to check for

- Founder best case against employee average; preferences and dilution ignored.
- Founding for identity, or "playing house": raise, office, hires, no loved product.
- Waiting for explosive traction before any step.
- Comparing yourself with a stereotype of a founder.

## Examples, not benchmarks

$100M sale x 10% = $10M. 5 bps of $20B = $10M, if joined at $500M and grown 40 times. Tan estimates he gave up $200M by refusing an offer. Benchling had no revenue for over a year after YC. Wundrbar's founder became Airbnb's first employee.

## International founders

Graham notes more stigma around failure in some places. Giga's founder showed his parents a return-to-job plan. A visa can forbid unpaid or self-employed work: ask immigration counsel before any step.

## Output

Motive check | reasons table | worst case with months | EV table, sensitivity, break-even | evidence so far | decision: start, join or wait until (date, event).

## Stop and limits

The calculation is pre-tax, undiscounted and only as good as its guesses. Not financial, tax, legal or immigration advice; not reviewed by a lawyer or CPA. Check employer agreements before side work. If the person sounds in distress, stop and suggest human support.

## Sources

- [How to Start a Startup: Introduction (Sam Altman, Dustin Moskovitz)](https://www.ycombinator.com/library/dQ-how-to-start-a-startup-introduction), [How and Why to Start a Startup (Sam Altman, Dustin Moskovitz)](https://www.ycombinator.com/library/7e-how-and-why-to-start-a-startup): motives, model, funnel
- [Why to Not Not Start a Startup (Paul Graham, 2007)](https://www.ycombinator.com/library/8x-why-to-not-not-start-a-startup), [Before the Startup (Paul Graham, 2014)](https://www.ycombinator.com/library/8y-before-the-startup), [A Student's Guide to Startups (Paul Graham, 2006)](https://www.ycombinator.com/library/93-a-student-s-guide-to-startups), [Hiring is Obsolete (Paul Graham, 2005)](https://paulgraham.com/hiring.html): Graham's reasons, students, age
- [Should You Start a Startup? (Harj Taggar, YC)](https://www.ycombinator.com/library/GV-should-you-start-a-startup): motivation, worst case, side projects
- [My $200 Million Startup Mistake (Garry Tan)](https://www.ycombinator.com/library/Jh-garry-s-channel-my-200-million-startup-mistake), [How to Apply and Succeed at YC (Dalton Caldwell)](https://www.ycombinator.com/library/It-how-to-apply-and-succeed-at-yc): Tan's counter; who should not apply
- [Why Two IIT Engineers Turned Down $550K Jobs (Varun Vummadi, Giga)](https://www.ycombinator.com/library/be-why-two-iit-engineers-turned-down-550k-jobs-to-build-a-startup), [Ryan Petersen on scaling Flexport (with Garry Tan)](https://www.ycombinator.com/library/Jo-garry-s-channel-flexport-ceo-ryan-petersen-on-scaling-a-startup-from-zero-to-8b): boats or side income
- [Alfred Lin (Sequoia) at Startup Grind](https://www.youtube.com/watch?v=DUEuerlTKUA), [How Future Billionaires Get Things Done (Michael Seibel, Dalton Caldwell)](https://www.youtube.com/watch?v=ephzgxgOjR0): worst case and regret; undivided teams
- [Numeral (Sam Ross, CEO)](https://www.ycombinator.com/library/d7-numeral-building-the-global-tax-platform): life goals first
