---
name: inviting-beta-users
description: Builds a waitlist survey, scores applicants, proposes a weekly invite batch and defines when to open. Use when a founder says "we have 5,000 on the waitlist, whom do we let in?", "write the waitlist survey", "run our private beta" or "when do we open?". Not for the launch decision itself, see deciding-launch-timing, or for public launches.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Inviting beta users

Prevents inviting by arrival order, drowning in misfits, and serving only fans while fitting users stay outside.

## Light path

Give three survey questions and a first-batch rule: best fit and clearest problem first.

## Ask

- Who is the target customer (ICP: the type you most want)? Which fields can be checked?
- Signup data, if any. How many people can be supported weekly?
- What counts as still active after a period the founder sets?

## Procedure

1. Write the announcement in the target user's language.
2. Survey: why do you want it, what do you use now, and how does it go wrong, plus ICP fields. Tell people openly that answers affect the order of invitations.
3. Score 0-5 each: fit, pain specificity, workaround effort. Keep answers with the score.
4. Rank a batch of 10 with [references/calculation.md](references/calculation.md). Columns: `id,fit,pain,effort`. Rows with any zero go last.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Read the batch by hand. Reserve a place for a fitting user with a different setup, to avoid only fans.
6. Invite about ten a week. Email daily users weekly and track in-app feedback.
7. Ship a revised version for each group.
8. Board: enablers (make keen users much happier) and blockers (stop a fitting user adopting). Review blockers periodically.
9. Checkpoint: open when early retention stays high for two or more groups (house rule on "two").

## Decision rules

- Linear invited about 10 a week, from roughly 10,000 emails; about 10% became users in the first beta year, and about 1,000 daily users existed at public release. An example, not a target.
- Productboard matched public profile data and form answers to segment dimensions. Use data people gave or would expect; check privacy rules.
- Score = fit x pain specificity x workaround effort (house rule formula). It ranks, it does not judge people.
- Feedback from misfits is noise; from fitting users who leave, it is evidence (see `triaging-feature-requests`).
- Small team, reverse the rule: if support is full, pause invites rather than add silent users.

## Mistakes to check for

- Inviting by arrival. Overreacting to misfits.
- Reading every request as a feature to build.
- Pretending a list is scarcer than it is.
- Waitlist left cold; people forget.

## Output

1. Announcement draft and 5-question survey.
2. Rubric with examples per score.
3. Weekly batch table: id | score | why | invited.
4. Enabler/blocker board.
5. Opening gate: measure, level, groups needed.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not send invitations. Protect personal data: share only ids and scores when possible. Do not score on protected traits or proxies for them. Draft only.

## Sources

- [Karri Saarinen, Linear (First Round)](https://review.firstround.com/linears-path-to-product-market-fit/): cadence and figures.
- [Hubert Palan, Productboard (First Round)](https://review.firstround.com/productboards-path-to-product-market-fit/): screening form.
