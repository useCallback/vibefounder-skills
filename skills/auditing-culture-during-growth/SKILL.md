---
name: auditing-culture-during-growth
description: Produces a growth alarm (share of new people), cross-company pulse, manager feedback versus results grid, meeting cleanup and fix list. Use when a founder asks "are we growing too fast culturally", "what broke between 20 and 50 people", "create a manager feedback score" or "too many meetings since we grew". Not for quarterly employee surveys (running-culture-surveys) or headcount planning.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Auditing culture during growth

Prevents a company where most people are new, managers are judged only by output, and old meetings never die.

## Light path

New share = new hires / ending headcount. Report it, list meetings with no decision, and interview five non-managers about what got harder.

## Ask

- Start and end headcount, hires and exits by date.
- Managers, team results, confidential team feedback counts.
- Recurring meetings and purpose.
- Slow decisions and where work stops.

## Procedure

1. Compute new share at year end, now and under the plan. Count hires still present; show exits separately.
2. Hold a mixed group of non-managers with founders. Managers do not choose or run it.
3. Ask: what did you know before that you now have to search for; what rule no longer fits; who decides?
4. Collect manager feedback. Report only groups of five or more (house rule).
5. Plot feedback against team results on a 2x2.
6. Investigate the mixed cells: good results with poor feedback, and the reverse. Look for causes before judging.
7. Delete, shorten or redesign meetings built for an older size.
8. Set an escalation rule for stuck work.
9. Assign fixes, owners, dates. Recheck in one quarter.

## Decision rules

- Applied Intuition tries to at most double in a calendar year, because beyond it most people are new. Example: 20 to 50 gives at least 30 / 50 = 60% new.
- Applied's employees answer about 50 manager questions every six months. Small companies need far fewer.
- Meet only for a decision or a hard-to-write matter; default 15 minutes (Parikh).
- Stuck more than 24 hours: escalate (Parikh). Branch: allow longer for research work with a named next check (house rule).
- **Stay tiny or grow:** NFX argues for tiny teams; Applied accepts bounded growth. Branch: does the customer result need more people after removing work and using tools?
- Applied reports 70 to 80% of managers promoted internally at over 1,300 people: example, self-reported.

## Mistakes to check

- A feedback score with no results, or results with no feedback.
- Managers controlling the feedback group.
- Punishing a manager for a hard necessary change.
- Process added, never removed.
- Treating leave, part-time status or remote location as weak commitment.

## International founders

Global customers brought 11 pm calls at Applied. Count out-of-hours load by team, rotate it and check local working-time rules.

## Output

1. New-share table: date, new, total, %.
2. Pulse themes with evidence.
3. Manager grid with safe counts and next question, not a verdict.
4. Meeting table: purpose, decision, keep, shorten, stop.
5. Fix list with owner and date.

## Limits

Do not rank individuals for dismissal from the grid. For one person, see `deciding-keep-move-or-exit` with dated evidence. Privacy and monitoring rules vary. Not reviewed by a lawyer or CPA.

## Sources

- [Firsthand: Applied Intuition (Malhar Patel, Deputy CTO)](https://review.firstround.com/firsthand-applied-intuition/): growth limit, manager feedback
- [Two competing bets (Jay Parikh, Microsoft)](https://review.firstround.com/the-fastest-way-to-learn-is-to-run-two-competing-bets-jay-parikh-evp-coreai-microsoft/): meetings, escalation
- [The 3-person unicorn startup (James Currier, NFX)](https://nfx.com/post/the-3-person-unicorn-startup): small-team argument
