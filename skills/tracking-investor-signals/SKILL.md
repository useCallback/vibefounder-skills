---
name: tracking-investor-signals
description: Translates investor replies into no, tracking, commitment or cash, and drafts the next-step question and confirmation note. Use when a founder asks "did they say yes", "what does this VC email mean", "they love it but want to keep in touch", "how do I find out where I stand", or "can I say we raised $800k". Not for chasing investors automatically or reading private messages.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Tracking investor signals

Founders hear interest as agreement. Then they stop searching, announce money they do not have, or wait for someone who already left.

## Light path

Paste the message. Return the state, the words that show it, and one question that forces the next step. Stop.

## Ask

- Exact words and actions, in order, with dates. Not the founder's impression.
- Who said it: partner with a vote, associate, or assistant.
- What is conditional, and on whom.
- What was agreed as the next step.

## Procedure

1. Copy the exact words. Underline any condition ("if", "once", "depending").
2. Default state is no. Move up only on evidence:
   - **No**: passed, silent, or only warm words.
   - **Track**: a dated next step with the person who decides.
   - **Commitment**: definite amount and terms, no condition, in writing.
   - **Cash**: in the company account.
3. Find the required path: steps left, people, length.
4. Draft the question to leave no meeting without: what happens next, what must be decided, by whom, by when.
5. For a verbal yes, draft the same-day confirmation: amount, instrument, cap or price, date, dependencies.
6. Set a reminder date. Rescore weekly by actions; spend less time on those who stopped moving.
7. Choose one action per investor: ask, wait until a date, replace, close.

Checkpoint: update `building-investor-pipelines` with status and date.

## Decision rules

| They say | Treat as | Who |
|---|---|---|
| "Very excited, let's keep in touch" | Not now | Graham |
| "Too early" | They cannot tell yet | Graham |
| "We will join once you have a lead" | No | Graham |
| "Who else is investing?" | Decline to name people; confirmed commitments may be shared with permission | Graham; YC role-play |
| New obstacle after each one cleared | Assume it will not close | Graham |
| More partners and time after meeting one | Real interest | Hogarth, via Graham |
| Verbal yes | Email it at once | Conway |
| Term sheet (written offer of main terms) | Ask how many of their last ten closed | Graham |

- A CFO quoted by Graham put breaks at weaker firms as high as half. Dated and one voice.
- Five or six meetings without a signal is too many (Seedcamp 2009).
- Funds gain by waiting, so slowness alone is not bad faith (Drory, Lee).

**Persist or drift away?** Bosmeny's sales advice is to keep following up; Graham says drift away. Persist with someone who acts each time. Drift from someone who only delays.

**Create urgency?** Techstars suggests showing demand; Graham warns never to fake it. Share only true, current facts.

## Mistakes to check for

- "We raised $800k" when nothing has arrived.
- Counting two investors who each wait for the other. That is one dependency and zero commitments.
- An associate's enthusiasm as the firm's view.
- No date on the next step.

## Output

| Investor | Exact words | State | Condition | Next question | Date |
|---|---|---|---|---|---|

Plus drafted confirmation notes and a true "banked / written / other" line.

## Stop and limits

Draft only. Whether a message or term sheet binds anyone is for counsel. Not reviewed by a lawyer. Do not read accounts the founder has not shared.

## Sources

- [How to Raise Money](https://paulgraham.com/fr.html), Paul Graham and [The Hacker's Guide to Investors](https://paulgraham.com/guidetoinvestors.html), Paul Graham: no-until-definite rule, soft-no translation
- [A Fundraising Survival Guide](https://paulgraham.com/fundraising.html), Paul Graham: force a step, slow no
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: confirm in writing (Conway)
- [How to Talk to Investors](https://www.ycombinator.com/library/dc-how-to-start-a-startup-sales-and-marketing-how-to-talk-to-investors), Seibel, Caldwell, Younis and Bosmeny, YC lecture: wired money counts, persistence in sales
- [How to Fund a Startup](https://paulgraham.com/startupfunding.html), Paul Graham: closing-rate question, break rate
- [How VCs Become Assholes](https://nfx.com/post/how-vcs-become-assholes), Omri Drory, NFX and [Raising Money and Succeeding Long-Term](https://www.ycombinator.com/library/JM-how-to-start-a-startup-raising-money-and-succeeding-long-term), Jess Lee, Sequoia and Aaron Harris, YC (2017): why funds go slow
- [How Is the Early Stage Funding Market?](https://seedcamp.com/views/how-is-early-stage-funding-market/), Seedcamp 2009: meeting limit
- [Investor Herd Dynamics](https://paulgraham.com/herd.html), Paul Graham: truthful competition
