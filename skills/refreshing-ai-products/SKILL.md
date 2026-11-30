---
name: refreshing-ai-products
description: Runs an audit after a new model release to remove scaffolds, retry failed ideas and compare old and new evals. Use when a founder says "a new model launched, what should we remove or retry?", "re-test our shelved AI features" or "did the upgrade break anything?". Not for building the first eval set, see building-ai-evals, or choosing a vendor price.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Refreshing AI products

Prevents keeping workarounds for problems the new model does not have, and shipping an upgrade that breaks a case that worked.

## Light path

Pick three prompt rules that look like workarounds. Remove one at a time against about ten good tests.

## Ask

- Prompts, scaffolds, tool list, and shelved prototypes with why each failed.
- Existing evals and the current pass rate. No numbers, no comparison.
- Who can test with you this week?

## Procedure

1. Read every prompt and scaffold (forced steps, checks, lists).
2. Mark each that exists because the old model was weak.
3. Remove individually against about 10 good evals. Keep a log of each with and without.
4. Put the new model into failed prototypes.
5. Ask about five trusted testers.
6. Ask the model why it erred, then verify yourself.
7. Recheck onboarding; earlier lessons on what users need may be old.
8. Compare old and new pass rates: use the calculation reference in the `building-ai-evals` skill, one version per model.
9. Release as a labelled preview, with rollback.
10. Keep a list of products that do not work yet, and retry date.

## Decision rules

- Keep a few products that do not work yet, for the next model (Wu). Keep helpful user-facing status even when the model no longer needs it. Personality is part of quality.
- Forced to-do lists helped early Claude Code and were later unnecessary. Every's writing judge struggled for about three months, then a newer model handled it (Shipper). Two examples, no promise.
- **Build for today's model or tomorrow's?** Build value now, plus cheap future prototypes (house rule).
- The model's explanation of its error is a clue, not proof.
- Any regression in a severe case blocks release, whatever the average (house rule).
- Claude Code later added a tutorial against an earlier rule, so onboarding learnings can be stale (Wu).

## Mistakes to check for

- Removing many scaffolds at once.
- Overlapping features that confuse newcomers.
- Comparing on tuned cases only.
- Changing the model and the prompt in the same step.

## Output

1. Scaffold list: text | why it existed | with | without | keep or remove.
2. Prototype retest: idea | old failure | new result | next.
3. Eval comparison: old, new, regressions, severe cases.
4. Release choice, preview label text, rollback, retry date.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not switch production models. Check whether vendor terms, data handling or price changed. Domains with safety stakes need a reviewer. Draft only.

## Sources

- [Cat Wu, Anthropic](https://www.youtube.com/watch?v=PplmzlgE0kg): scaffolds, previews, Claude Code. [Dan Shipper, Every](https://www.youtube.com/watch?v=crMrVozp_h8): writing judge.
- [Amol, Head of Growth, Anthropic](https://www.youtube.com/watch?v=k-H4nsOTuxU): rechecking growth learnings.
