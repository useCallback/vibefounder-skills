---
name: running-support-loops
description: Sets up support for a small team with a rota, response bands, ticket tags, fix and docs lists and a leaver routine. Use when a founder says "set up support for our 5-person team", "turn 400 tickets into a roadmap" or "cut tickets without hiring". Not for automating support with an agent, see ranking-automation-work, or judging single requests, see triaging-feature-requests.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Running support loops

Prevents support becoming someone else's pain, so the same fault creates tickets every week.

## Light path

Give a two-week rota, five ticket tags and one rule: whoever built it fixes the repeated cause.

## Ask

- Team size, hours, channels, tickets per week, minutes per ticket if known.
- Top ten recent tickets with personal data removed.
- Who can change the product and the docs?

## Procedure

1. Give every builder a shift, founders included.
2. Set response bands the team can keep. Track unanswered tickets daily.
3. Tag: cost, performance, effect on the client, competitor or partner, missing knowledge.
4. Ask how the person feels, with a short optional field.
5. Weekly: rank causes by tickets x minutes. The builder owns each fix.
6. Reduce needed knowledge first: contextual help, defaults, tooltips, tested docs.
7. Look for the reason under a request; try a version that takes one or two weeks.
8. Contact new users and leavers (founder sends, agent drafts).
9. Put errors right and say what you fixed. Show changes since the last login.
10. Write a weekly thank-you. Review the rota every quarter so it does not lapse.

## Decision rules

- Direct exposure to live users: at least two hours every six weeks (Spool, cited by Hale). Wufoo did four to eight hours weekly.
- About 30% of engineering time on internal and help tools (Wufoo). One company's choice.
- Wufoo's bands: 7-12 minutes by day, one hour in the evening, 24 hours at weekends. The exact day hours are missing from the transcript; verify before copying.
- **Which channel?** Clay centralised support in a community Slack. Instant-data products may need chat. Condition: does a delay stop the user's work?
- **Churn or conversion?** Hale treats a 1% gain in either as equal; that is simplified. Use your own numbers.
- Keep it personal until volume breaks it: Teespring's founders did support until $130-140k a month; a Gusto founder onboarded about the first fifty companies.
- Wufoo, ten people with about 500,000 users, handled about 400 issues weekly; its emotion field was filled 75.8% of the time; a docs redesign cut tickets 30% (verify).

## Mistakes to check for

- Silence. Outsourced pain. A yearly all-hands support day that fades.
- Literal requests treated as fixes.
- Existing users ignored for new ones.
- Response targets nobody can keep.

## Output

1. Rota and response bands, with what happens out of hours.
2. Tag list and weekly report: cause | tickets | minutes | owner | fix or docs | date.
3. Docs list ranked by tickets avoided.
4. Leaver and new-user message drafts.
5. Monthly numbers to track: unanswered, repeat causes, minutes.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Never send. Remove personal data before analysis. Refunds, threats, safety or legal complaints go to the founder the same day (not reviewed by a lawyer or CPA).

## Sources

- [Kevin Hale, Wufoo (YC)](https://www.ycombinator.com/library/JK-how-to-start-a-startup-building-products-users-love): rota, bands, tags, Wufoo figures.
- [Tang, Williams and Kan (YC)](https://www.ycombinator.com/library/JL-how-to-start-a-startup-getting-started-getting-press-and-doing-things-that-don-t-scale): founder support.
- [Kareem Amin, Clay (First Round)](https://review.firstround.com/clays-path-to-product-market-fit/): community Slack. [Tomer London, Gusto (First Round)](https://review.firstround.com/gustos-path-to-product-market-fit/): founder onboarding.
