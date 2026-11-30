---
name: launching-to-developers
description: Plans a developer launch covering community work, a plain Show HN post, docs, engineer support and a sales hiring gate. Use when a founder says "write our Show HN", "how do we get developers to try this?", "audit our docs and support" or "when do we hire sales for a dev tool?". Not for choosing open source or pricing, see choosing-devtool-model, or non-developer products.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Launching to developers

Prevents marketing-style outreach that developers ignore and questions left unanswered in public.

## Light path

If only a Show HN post is wanted: ask what it does, what is new, how to try it without a sales call. Draft title plus four short paragraphs.

## Ask

- What does it do, for which developer, and what is technically new?
- Can a stranger try it now? What breaks?
- Which communities is the founder already active in?
- Revenue, self-serve usage, and who answers support.

## Procedure

1. Contact developers personally, network first. Ask whether friends open it and act, not whether they like it.
2. Help in relevant communities before mentioning the product. Say who you are.
3. Draft the post: what it is, why it exists, what is new or interesting, how to try it, known limits. No slogans.
4. Prepare answers to the likely hard questions. Reply to every comment, including rude ones, for the readers.
5. Make a live demo instead of a deck.
6. Docs rule: a feature is done only when the developers who built it have written its docs.
7. Put engineers on support; send repeated questions to the product.
8. Look for self-serve use inside companies. Show managers the value that exists, with permission.
9. Relaunch every few months with something real.
10. Checkpoint: a stranger gets from the first page to a working result using only the docs.

## Decision rules

- About $1M ARR (yearly recurring revenue) before the first sales hire; advocates at Series A or later, ideally from team or community (Dessaigne).
- Algolia had no sales deck before $10M ARR and asked each engineer for a monthly marketing idea. One company's path.
- Favour buyers where technical people influence the purchase (Dessaigne).
- **Launch early or late?** Dessaigne and Hu favour repeated early launches; Segment made five in about a month. Hsu delayed Retool's public launch because developers judge quality hard. Condition: is first use good enough that a skilled stranger stays? Use `deciding-launch-timing`.
- Supabase runs quarterly launch weeks; see `planning-launches`.

## Mistakes to check for

- Asking friends to vote or comment as strangers, or posting from hidden accounts.
- First-line support that cannot read code.
- A traditional marketing chief hired before there is a community.
- Forced signup or a sales call before seeing anything.
- Claims of speed or security without a test others can run.

## Output

- Show HN draft: title, body, known limits, link, founder identity.
- Prepared answers.
- Community table: place | how we help | rules checked | owner.
- Docs and support audit: page or question | problem | fix owner.
- Hiring gate and current distance to it.

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Draft only: never post, message or contact anyone. Check each community's current rules; they change. Do not publish benchmarks that the founder cannot reproduce.

## Sources

- [Nicolas Dessaigne, Algolia and YC](https://www.ycombinator.com/library/Lu-how-to-start-a-dev-tools-company): main rules, revenue gates, Algolia.
- [Diana Hu, YC](https://www.ycombinator.com/library/Is-tips-for-technical-startup-founders): Segment's sequence. [David Hsu, Retool (First Round)](https://review.firstround.com/retools-path-to-product-market-fit-lessons-for-getting-to-100-happy-customers-faster/): developer quality caution.
- [Paul Copplestone, Supabase (First Round)](https://review.firstround.com/how-supabase-became-the-essential-infrastructure-for-the-ai-era-paul-copplestone-co-founder-ceo/): launch weeks.
