---
name: maintaining-company-thesis
description: Writes and updates a one-page company thesis with bullets that must be true, confidence, evidence dates, expert objections and a trigger for a pivot review. Use when a founder says "write down why this company works and tell me when to change course", "is my idea actually contrarian", "update our thesis after these calls" or "which belief are we betting on". Includes a ledger checker. Not for scoring new ideas (screening-startup-ideas) or the pivot decision itself (deciding-pivot-or-persist).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Maintaining company thesis

Teams hold beliefs they never test, then call the loss of one a surprise. A dated ledger shows which belief is moving.

## Light path

Five bullets that must be true. Mark the one you have never tested. Write the cheapest test and a date.

## Ask

- What the company does, for whom, how it reaches them and how it makes money.
- Evidence for each belief, with dates.
- Strongest objection heard, and from whom.
- Cash and months, if the financing bullet matters.

## Procedure

1. Bullet what must be true: world state, first adopters and why, path to mass market, distribution, economics, financing.
2. Say what you know that informed sceptics do not.
3. Ask every smart person who will talk. Record the strongest objection and your specific answer.
4. Give each bullet confidence (0 to 100), key or not, last test date, evidence.
5. After each test or batch of calls, move confidence and say why.
6. Check the ledger for stale and falling bullets with [references/calculation.md](references/calculation.md).
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
7. Rising: persist through bad news. Falling: list actions that would restore it. That list is the immediate plan.
8. If those fail and the next ideas look weaker than those tried, open deciding-pivot-or-persist.

**Checkpoint:** each change in confidence names a fact. "Feels better" is rejected.

## Decision rules

- If no knowledgeable person disagrees, it is not contrarian for that audience (Hoffman).
- "I am smarter" is not a reason.
- Confidence not measured for long counts as falling. The 45-day default is a house rule.
- Distribution is more basic than product idea; financing more basic still (Hoffman).
- Take one focused risk that makes other things fall into place; minimise the rest.
- New category: say why fast adoption is plausible.
- Graham: hold beliefs in degrees; be correct and new; be determined and flexible.

**Disagreement, kept apart: market size**

Slack's founders badly underestimated theirs, and D'Angelo would not rely on sizing. Hoffman wants an explicit market thesis. Branch: argue the path to large, distrust the number.

## Mistakes to check for

- An odd combination mistaken for an insight.
- "People will love it once it exists."
- Performing openness while ignoring the objection.
- Waiting until there is no room to move.
- Twenty bullets. Keep key ones under six (house rule).

## Examples, not benchmarks

Critics said LinkedIn had no value below 500K to 1M members; the answer was that interest alone could seed growth. PayPal burned $12M in August 2000 with no revenue. Splitting dinner by PalmPilot failed a thought test: zero or one device per table.

## International founders

Make each country-specific assumption its own bullet. A belief proved in one market is untested in the next (house rule).

## Output

1. One page: bullets | key? | confidence | last test | evidence | objection | answer.
2. Checker alerts: stale, falling, untested.
3. Action list to restore falling bullets.
4. Next test and date; pivot review yes or no.

## Stop and limits

Confidence numbers are judgement and cannot be multiplied into a probability of success. The agent does not set them: the founder does. Keep the ledger private if it holds cash or customer facts.

## Sources

- [How to be a Great Founder (Reid Hoffman)](https://www.ycombinator.com/library/dX-how-to-start-a-startup-how-to-be-a-great-founder): thesis, confidence rule, examples
- [What Actually Makes A Startup Durable (YC)](https://www.ycombinator.com/library/as-what-actually-makes-a-startup-durable): hypotheses and sub-hypotheses
- [How to Think for Yourself (Paul Graham)](https://paulgraham.com/think.html): degrees of belief
- [What We Look for in Founders (Paul Graham)](https://paulgraham.com/founders.html): determination with flexibility
- [How to Get Ideas and Find What's Working (Stewart Butterfield, Adam D'Angelo)](https://www.ycombinator.com/library/8B-how-to-start-a-startup-how-to-get-ideas-and-find-what-s-working): D'Angelo and Slack on sizing
