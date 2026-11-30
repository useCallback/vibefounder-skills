---
name: designing-onboarding
description: Turns founder-led onboarding into a guided self-serve path, with a friction log, activation event, reverse-demo plan and rewritten first-moment copy. Use when a founder says "walk our signup like a new user", "what is our activation event?", "run a reverse demo", "users freeze on our empty screen" or "build an onboarding checklist". Not for login screens, see auditing-signup.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Designing onboarding

Prevents celebrating signups while new users watch, freeze and leave before any real value.

## Light path

Work from a test account or screenshots; log every click that raises a question. Without either, ask for screenshots rather than imagining the flow. Give the top five fixes and one activation candidate.

## Ask

- First user, first job, the point where value is real.
- Access to a test account, screenshots or recordings. Counts for signup and first value.
- Who currently onboards by hand and what do they repeat?

## Procedure

1. Onboard people manually and record hesitations.
2. Fresh account: click everything, log annoyances. Repeat after six months.
3. List first moments: ad, page, signup, email, login, empty state, error, docs, first support.
4. Name the opinionated best path and the first real value.
5. Define activation beyond signup. Use counts, never a guess.
6. Reverse demo, 30 minutes: the customer shares a screen and drives; you guide them to solve their own problem. Interrupt only for something important.
7. Show a possible outcome, then a low-stakes guided task. Teach by doing.
8. Fix function before charm. Remove a real pain, for example filling the API key in the docs.
9. For business customers keep a sheet of about ten steps: kickoff, requirements, data owner, integration owner, user communications.
10. Alert sales on signups from promising companies. Move support out of plain email and tag tickets.
11. Turn repeated help into product. Remeasure time to first value and completion by step.

## Decision rules

- Activation examples (dated): Stripe, three payments from different customers; Notion, at least two invites plus content. Pick your own from data.
- Opinionated and interruptive must be balanced by interactive (Superhuman's translation of human onboarding).
- **Cut steps or add them?** Amol says remove friction that does not show fit, but add questions that drive a recommendation. Claude Code added a tutorial against an earlier rule (Wu). Test at volume; small products should watch people.
- Ask how they worked yesterday and what must change; this helps business customers activate.
- Taken-for-granted quality comes before delight; wit is safer than humour (Hale). API docs count as user experience.
- Early ticket volume can stand in for engagement (Webflow).
- Signup may follow familiar patterns; product onboarding can be opinionated.
- Mercury spent a quarter on quality while ignoring metrics, and completion rose (size undisclosed).

## Mistakes to check for

- A tour the user may skip and never act in. Generic forms. Jokes over failures.
- New tool that looks like a familiar substitute, so users bring wrong expectations. Airtable used colours and templates to signal database, not spreadsheet.
- Inconsistent implementation between customers.

## International founders

Adapt culture, not only words (Canva). Test each language version.

## Output

1. Friction log: moment | what happened | fix | owner.
2. Activation definition with the counts behind it, plus cohort rate (activated / signups).
3. Reverse-demo agenda and 10-step customer sheet.
4. Rewritten empty state, error, welcome email, sales alert rule.
5. Test plan and remeasure date.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Do not message users. Record calls only with consent. Use `running-usability-tests` for sessions and `diagnosing-retention` for cohorts. Draft only.

## Sources

- [Cristina Cordova, ex-Stripe and Notion (First Round)](https://review.firstround.com/23-tactical-company-building-lessons-learned-from-scaling-stripe-and-notion/): fresh-account audit, activation, invites. [Amol, Head of Growth, Anthropic](https://www.youtube.com/watch?v=k-H4nsOTuxU); [Cat Wu, Anthropic](https://www.youtube.com/watch?v=PplmzlgE0kg): friction and tutorials.
- [First Round, 30 pieces of advice, 2025](https://review.firstround.com/the-30-best-pieces-of-company-building-advice-we-heard-in-2025/): Anand (Clay), Vohra (Superhuman), Berner. [Bryant Chou, Webflow (First Round)](https://review.firstround.com/webflows-path-to-product-market-fit-lessons-on-creating-a-market-with-rigorous-customer-empathy/): tickets as signal. [David Lieb, cohort retention (YC)](https://www.ycombinator.com/library/LV-how-to-improve-cohort-retention): cohorts.
- [Kevin Hale, Wufoo (YC)](https://www.ycombinator.com/library/JK-how-to-start-a-startup-building-products-users-love); [Cameron Adams, Canva (First Round)](https://review.firstround.com/canvas-path-to-product-market-fit-2/); [Andrew Ofstad, Airtable (First Round)](https://review.firstround.com/airtables-path-to-product-market-fit-lessons-for-building-horizontal-products/): first moments.
