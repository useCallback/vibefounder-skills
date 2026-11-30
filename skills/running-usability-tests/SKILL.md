---
name: running-usability-tests
description: Writes a strict silent test for three to five people with tasks, moderator rules, an observation sheet and ranked blockers. Use when a founder says "plan a usability test", "script five sessions", "where did users struggle?" or "test before tomorrow's launch". Not for asking whether people like the idea or for measuring rates.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Running usability tests

Prevents helping users past a fault, so the fault ships.

## Light path

One task, three target users, one page of rules. Give the script and observation sheet.

## Ask

- Target user, one real task, and what counts as finished.
- Real app or clickable prototype? In person possible? Consent to record?

## Procedure

1. Choose 3 to 5 target users. Nobody who knows the product.
2. Write one task in the user's words, without naming buttons.
3. Open with: we test the product, not you; please be blunt; say what you think. I may not answer questions until you finish.
4. Give the task once.
5. Say and touch nothing until they finish or ask to stop.
6. Log pauses, words, wrong turns and time. Copy words exactly.
7. Afterwards ask: what did you expect, what was unclear, what would stop you using this?
8. Rank blockers by how many people hit them and whether the task was lost.
9. Fix the worst. Retest with fresh people before each launch.

## Decision rules

- Three sessions show the worst faults (Rusenko). Never infer rates from this sample.
- Use tests to learn why people would not use it, not to collect liking (Cagan).
- For need discovery use 5-10 one-hour interviews instead, plus metrics later (Rusenko).
- Small A/B samples are not evidence. Anecdotes are fine early.
- Weebly example: a two-field signup was read as a login; a tech-savvy tester stalled about 45 seconds; adding a name field fixed it.
- House rule: agree a stop word. If the person is distressed, end the session and thank them.
- House rule: each language version needs its own test.

## Mistakes to check for

- Pointing, nodding, explaining labels.
- Asking "would you use this?".
- Testing colleagues or friends.
- Five tasks in one session so nobody finishes.
- Changing the design between people in one round.

## Output

```
Task: ...          Finished when: ...
Person (role) | finished y/n | time | pauses | exact words | wrong turns
```
Then a ranked list: blocker | people hit (n of N) | task lost? | fix | retest date. Add opening words, closing questions and a consent line.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not recruit or contact people. Ask for consent before recording; remove names and personal data from notes. Minors, patients or sensitive topics need specialist guidance.

## Sources

- [David Rusenko, Weebly](https://www.youtube.com/watch?v=0LNQxT9LvM0): silent method, session counts, Weebly case.
- [Marty Cagan, The nature of product](https://www.youtube.com/watch?v=h-KVGHoQ_98): purpose of tests.
