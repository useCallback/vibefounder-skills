---
name: running-discovery-interviews
description: Writes a non-leading interview script, rehearses it, checks a transcript for leading questions, or turns 5 to 50 interview notes into ranked problems and one hypothesis. Use when a founder says "write an interview guide for CFOs", "play a skeptical customer", "review my transcript, did I lead the witness", "I have 8 interview notes, what do I build" or "plan 100 discovery calls". Includes a transcript checklist. Not for choosing whom to interview (planning-customer-research) or in-person visits (visiting-offline-customers).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Running discovery interviews

Interviews fail when the founder sells, or asks people to predict themselves. Ask about what already happened.

## Light path

Give five questions: what is hardest about X; tell me about the last time; why was it hard; what have you tried; what do you dislike about that? (Migicovsky.) Add "tell me more". Ten to fifteen minutes can be enough.

## Ask

- What you are trying to learn (one goal) and the decision it feeds.
- Stage: problem unknown, or testing a sketch or price.
- Transcript or notes if any, with permission to use them.

## Procedure

1. Write the hypothesis and three unknowns: do they care, why, who inside cares most.
2. Open: who you are, ask for help, ask permission to record.
3. First-stage script: how do you do X today; hardest part; why; how often; why it matters to the company; what you do now to solve it. Walk the workflow end to end; ask for a screen share of the workaround.
4. On a surprise, say "tell me more" and stay silent.
5. Keep product and features out of first-stage calls.
6. **Predict** each answer beforehand. Log matches.
7. After each call check the transcript with [references/calculation.md](references/calculation.md), using the founder's speaker name and the product words. Read every flag in context and rewrite the question. See [question banks](references/question-banks.md).
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
8. After 5 to 10 calls, group notes by problem and rank: frequency, spend, urgency. Include themes outside your hypothesis.
9. Apply the value test (below), state one hypothesis and one test. Go back to the same people with the result.

**Checkpoint:** at least one past event with date, cost or workaround per interview. Compliments count as nothing.

## Decision rules

- **Value test** (Alstromer): do they pay for another solution? Are they content with a basic tool such as a spreadsheet, so you must be dramatically better? Is this buyer type easy to sell to?
- No attempt to solve it suggests weak pain (Migicovsky).
- Forbidden early: will you use it; which features; yes/no questions; describe a better product; two questions at once.
- Stop when you predict 70 to 80% of the next answer (Jackson). Otherwise continue, whatever the count.
- Counts in the sources range from five deep immersions (Mellinger) to over 1,000 (Palan), about 10 a week for 20 weeks (Aleph), and 25 to 50 talks (a range from the video sources). They are examples. Own pain plus a clearly failing incumbent needs fewer.
- Fixed-guide version (Ritter): the same ten questions to about 50 people, open question first and last, three introductions requested, late answers read first.
- Email interviews give no follow-up and are nearly useless (Shear).
- End an off-profile call early and politely (Palan).

**Disagreements, kept apart**

- *Show something?* Labelbox brought mock-ups; Shear says do not. Branch: unknown problem, nothing; expert credibility or solution testing, a static mock-up.
- *Hypotheticals?* Migicovsky forbids them; Graham moves to what-if after life questions. Branch: only after the facts are on record.
- *How much validation?* Cagan: do not over-validate a problem the founder already knows; spend the time on the solution.
- *People you know:* access and vocabulary, yes; validation, only strangers or payers (house rule, joining Alstromer and Glasgow).
- Thiel distrusts asking; Blank and Rusenko require it. Take problems from users and the leap from you.

## Mistakes to check for

- Talking more than half the time (house-rule flag, not a law).
- Building literal requests. Gmail users asked for a split inbox when loading was slow; Airbnb guests wanted phone numbers when they lacked trust.
- Interrogation tone, or note-taking that breaks contact.
- Snowball samples that stay in one network.
- Handing all customer contact to others.
- Reading silence as hatred. It is indifference; contact again.

## International founders

Mellinger went in person first in India, Colombia, Saudi Arabia, the UK, China and the US, then remote. Honest outsider status can earn patient explanations. A fintech in Mexico became Aleph's first customer about 18 months after a discovery call: keep old contacts.

## Output

Choose: script | rehearsal with critique | marked transcript (turn, problem, rewritten question) | synthesis: problem ranking with counts and quotes supplied by the founder, surprises, one hypothesis, next test.

## Stop and limits

Never invent quotes or answers. In rehearsal, say it is role-play and not evidence. The checker reads English patterns only. Recording consent differs by place: check; not reviewed by a lawyer. Next: grading-demand-signals.

## Sources

- [How to Talk to Users (Gustaf Alstromer, YC)](https://www.ycombinator.com/library/Iq-how-to-talk-to-users): script, value test
- [How to Talk to Users (Eric Migicovsky, YC, Pebble)](https://www.youtube.com/watch?v=MT4Ig2uqjTc): five questions, past events
- [Talking to Users (Emmett Shear, Twitch)](https://www.ycombinator.com/library/JQ-how-to-start-a-startup-talking-to-users): no features, detective mode
- [Building Product, Talking to Users, and Growing (Adora Cheung, Homejoy)](https://www.ycombinator.com/library/dS-how-to-start-a-startup-building-product-talking-to-users-and-growing): honesty and distance, survey bias
- [8 Product Hurdles Every Founder Must Clear (Ryan Glasgow, Sprig)](https://review.firstround.com/8-product-hurdles-every-founder-must-clear-this-pm-turned-founder-shares-his-playbooks/), [Don't Talk to Customers? (Marty Cagan)](https://www.svpg.com/dont-talk-to-customers/), [The Nature of Product (Marty Cagan)](https://www.youtube.com/watch?v=h-KVGHoQ_98): strangers; direct contact
- [A Research Thinking Toolkit (Jeanette Mellinger)](https://review.firstround.com/a-research-toolkit-for-the-discovery-phase/), [Productboard's Path to PMF (Hubert Palan, CEO)](https://review.firstround.com/productboards-path-to-product-market-fit/): depth versus volume
- [Alma's Path to PMF (Harry Ritter, CEO)](https://review.firstround.com/almas-path-to-product-market-fit---8212--how-to-pivot-and-succeed-as-a-solo-non-technical-founder/): standard guide
- [A Framework for Finding Product-Market Fit (Todd Jackson, First Round)](https://www.youtube.com/watch?v=yc1Uwhfxacs): prediction stop rule
- [A Conversation with Paul Graham](https://www.youtube.com/watch?v=4WO5kJChg3w), [Lessons from 600+ YC Startups (Gustaf Alstromer)](https://www.youtube.com/watch?v=ZoKLofsp8u0), [The Principles of Lean (Steve Blank)](https://www.youtube.com/watch?v=S4nCY0H4598), [How To Find Product Market Fit (David Rusenko, Weebly)](https://www.youtube.com/watch?v=0LNQxT9LvM0), [Competition is for Losers (Peter Thiel)](https://www.ycombinator.com/library/dT-how-to-start-a-startup-competition-is-for-losers): hypotheticals, volume, dissent
- [Aleph: The AI Platform for Modern Finance](https://www.ycombinator.com/library/d1-aleph-the-ai-platform-for-modern-finance): weekly cadence, returning contact
- [Labelbox's Path to PMF (Manu Sharma, CEO)](https://review.firstround.com/labelboxs-path-to-pmf-founders-need-to-be-contrarian-and-right-heres-how/): early mock-ups
