---
name: planning-launches
description: Builds a ladder of several launches with a learning goal each, plus a before-and-after readout of growth. Use when a founder says "plan our launch week", "we launched once and it died", "plan our next five launches" or "did that launch work?". Not for whether to launch yet, see deciding-launch-timing, or for diagnosing a poor result, see diagnosing-weak-launches.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Planning launches

Prevents betting everything on one day and reading the spike as growth.

## Light path

Give the next three rungs only: one to friends, one to strangers, one to a community the founder already belongs to. Add one learning question each.

## Ask

- What works today, for whom, and what is not ready?
- Which communities does the founder truly belong to? Which email list exists?
- Any past launch numbers by day?
- Who answers users in the first 48 hours?

## Procedure

1. Find the smallest core useful on its own. Cut anything the founder can do by hand.
2. Landing page: domain, name, one line, contact, one call to action.
3. Build the ladder: silent; friends and family, kept short; strangers; each community in turn; waitlist or pre-order if real; social; each later feature.
4. Write one learning goal per rung, for example "can strangers finish setup?".
5. Check capacity: load, indexing, support, abuse. Then launch stable.
6. Look for the few users with an urgent problem. Talk to them first.
7. Collect emails with consent. Relaunch to your own list.
8. Keep shipping. Bundle work into a moment, or split it into one release per day for a week.
9. Measure with [references/calculation.md](references/calculation.md) (columns `date,value`, plus the launch date). Compare slope, not the spike.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
10. Record direct demand per item. Feed it into the next rung. Expect a dip after the spike.

## Decision rules

- Too early only if the product does nothing (Manalac). Minimal is fine, buggy is not (Graham).
- Out of 100 signups look for five or six with the acute problem (YC partners).
- Waitlists decay, so onboard fast. Press is hard before about $1M raised in the US and does not sustain growth (Manalac; verify).
- Aim for 10, then 100, who love it. Love or hate is useful, indifference is not (Keshre).
- Persistent requests can overturn scope: Supabase added Edge Functions after several launch weeks of demand.
- At scale use lab, alpha and beta stages with billing, abuse and security checks (Supabase). Label previews as possibly temporary and give docs, marketing and developer relations one launch room (Wu).
- Often or packaged? Wu ships often, with a cost of overlap and user fatigue. Airbnb packages two releases a year. Both can coexist: ship often, tell the story in packages.
- Rough launch or long fieldwork? YC favours rough for low-harm software. Maguey Exchange spent 18 months in the field first, in a trust-heavy regulated trade.
- Graham thinks too slow kills far more startups than too fast. Condition: a stable useful part exists.

## Mistakes to check for

- A relaunch that crashes and is not noticed (ColourLovers).
- Staying with friends, who are kind.
- Marketing tone in a community that wants plain talk.
- Reading any one company as a benchmark. Supabase reported about 20% bumps; Airbnb took around 1,000 days before its graph rose.

## Output

Table: date | rung | audience | message draft | metric | learning question | owner. Then a cut list, a capacity check, and a readout: slope before, slope after, requests by item, next rung. Say when fewer than 14 days exist on a side, because weekly rhythm can mislead (house rule).

Before handing over, check that:
- every number, name and quote comes from the founder or a listed source;
- guesses are marked and missing facts are left blank;
- the next action has an owner and date, or says who must choose them.

## Stop

Draft only; never post, message or buy ads. No fake scarcity, invented waitlist numbers, hidden accounts or asking for votes where a site forbids it. If pre-orders take money, refer terms to counsel (not reviewed by a lawyer or CPA).

## Sources

- [Kat Manalac, YC](https://www.ycombinator.com/library/Ir-the-best-way-to-launch-your-startup): launch ladder. [YC partners, Launch Sooner](https://www.ycombinator.com/library/LG-why-startup-founders-should-launch-companies-sooner-than-they-think): diagnosis and learning.
- [Paul Copplestone, Supabase (First Round)](https://review.firstround.com/how-supabase-became-the-essential-infrastructure-for-the-ai-era-paul-copplestone-co-founder-ceo/): launch weeks and stages. [The 18 Mistakes That Kill Startups (Paul Graham, YC)](https://www.ycombinator.com/library/8t-the-18-mistakes-that-kill-startups) and [Paul Graham, What Startups Are Really Like](https://paulgraham.com/really.html): useful core, speed.
- [The Hardest Lessons for Startups to Learn (Paul Graham, YC)](https://www.ycombinator.com/library/8w-the-hardest-lessons-for-startups-to-learn): release early lesson; Wufoo builder example. [Later Stage Advice for Startups (YC)](https://www.ycombinator.com/library/4q-later-stage-advice-for-startups): the dip.
- [Keshre, Groww (YC)](https://www.ycombinator.com/library/bb-groww-if-your-customers-don-t-love-it-or-hate-it-you-ve-already-lost): love or hate. [Rob Weir, Maguey Exchange (Techstars)](https://www.techstars.com/blog/founder-advice/maguey-exchange-cofounder-and-ceo-rob-weir-shares-three-critical-founder): field first.
- [Cat Wu, Anthropic](https://www.youtube.com/watch?v=PplmzlgE0kg): previews and launch room. [Brian Chesky, Airbnb](https://www.youtube.com/watch?v=4ef0juAMqoE): packaged releases.
