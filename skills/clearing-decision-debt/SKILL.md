---
name: clearing-decision-debt
description: Finds overdue decisions, measures who they block, gives each one owner and date, and prepares a short memo and pre-meeting talks for contested ones. Use when a founder says "find the decisions I am avoiding", "why is everything stuck at my desk", "who decides this", "fast or careful", "I am 52/48, help me call it", or "prepare a decision that needs three stakeholders". Not for ranking investments or bets (ranking-bets) or day-to-day delegation (deciding-what-to-delegate).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Clearing decision debt

Open decisions block people quietly. Avoiding them leaves a gap that fills with politics.

## Light path

For one decision: write the real question, the owner, the date, the deciding fact, and what happens if nothing is chosen. Stop there.

## Ask

- Open debates about people, pricing, strategy or customers, with the date each was first raised.
- How many people wait on each, and what another month costs.
- Who has been asked so far, and who thinks they own it.
- What the founder fears about each choice.

Unknown blocked counts stay unknown; do not estimate them silently.

## Procedure

1. List every stalled debate. Use dates from messages or notes when possible.
2. Follow `references/calculation.md` to rank open decisions and flag gaps.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
3. Take the top items by blocked person-days and the oldest one.
4. Name the avoidance: asking the whole team to vote, fear of being wrong, or fear of press, board or unpopularity.
5. Rewrite the question until it is the real one. "Should we reorganise sales?" may be "can this person do the job?"
6. Set a stance on speed, risk and cost, and say the tradeoff aloud.
7. Give **one** owner, full decision right, a date, and who is only consulted.
8. Contested? Prewire it:
   - collect facts; speak with each key person alone; record objections;
   - write options, one recommendation and the reason;
   - send a short note. The more senior the reader, the shorter;
   - confirm in the meeting.
9. Decide. Say what was chosen, why, and what would reopen it. Then all support it: debate, decide, unite.
10. Review at a set date. Change the stance if conditions changed.

## Decision rules

| Condition | Rule | Who |
|---|---|---|
| Ordinary, can be undone | Decide at about 70% of the information | Bezos, as told by Chaubard |
| Details are the product (safety, accuracy) | Do not trade accuracy for speed | same talk |
| Small consequence | Spend effort in proportion | Dharmesh Shah |
| 52/48 and reversible | Pick, and set a review date | house rule |
| You feel angry or afraid | Sleep first | Seibel, Caldwell |
| Facts are enough, you dislike the answer | Move toward it | Horowitz |
| Team or function exits in question | Only the CEO sees it all; votes are input | Horowitz |
| Large proposal blocked by one flaw | Split into small ones | Copplestone, Supabase |
| A talented person has capacity | Delegate, even if important | Sager, Plaid |

Disagreements:

- **Run at it or sleep on it?** Pause when the reaction is emotional; decide once facts suffice.
- **Meeting to confirm or to decide?** Cagan prewires so the meeting confirms. Applied Intuition uses meetings to decide. Prewire with many stakeholders; decide live in a small team with all the facts (house rule on the condition).
- **Slack or hire when on fire?** Plaid kept spare capacity and could pursue AI customers it saw about 18 months earlier. Supabase hired only under pressure and later regretted it. Keep slack when growth can be forecast.

**Faced with someone who argues faster:** Catmull waited a week and came back with a new argument. His account of Jobs: about a third ended each way, and a third of the time he was left to do it his own way.

## Mistakes to check for

- Two owners, or a committee as owner.
- "You research it, I will decide" presented as delegation.
- Clearing decisions in batches every four to six months. Halligan (HubSpot) saw the company move after each overdue batch.
- Bad news travelling slowly. Invite pushback.
- Confusing directness with humiliation.
- Surprising people in the room.
- A team at 100% use with no room for decisions or training.

**Founder test:** does this area run if you are away for two weeks? If not, it belongs in the register.

## Output

| Decision (real question) | Age | Blocked person-days | Owner | Date | Deciding fact | Flags |
|---|---|---|---|---|---|---|

Then a short memo for the top one: options, recommendation, reason, objections, what would reopen it. Add the median lag of decided items as the baseline.

## Stop / limits

Do not announce or send. Decisions about dismissal, pay, equity or legal claims: prepare facts and questions for counsel; not reviewed by a lawyer or CPA. Related: `ranking-bets`, `deciding-what-to-delegate`, `handling-setbacks`.

## Sources

- [What Makes a Great Founder](https://www.youtube.com/watch?v=dFT4xj57D7U), Ben Horowitz with Brian Halligan: avoidance, confrontation, batches.
- [Zigging vs. zagging](https://www.youtube.com/watch?v=dpw9Ue1HU48), Dharmesh Shah. [Founder habits](https://www.youtube.com/watch?v=0IShllkCHtY), Seibel and Caldwell. [How to Argue with Steve Jobs](https://www.youtube.com/watch?v=ihZJy9L4ew8), Ed Catmull. Auto-captions; verify.
- [Eric Sager](https://review.firstround.com/executive-function-eric-sager-coo-plaid/), [Katie Burke](https://review.firstround.com/the-most-politically-dangerous-role-in-the-c-suite-katie-burke-coo-harvey/), [Paul Copplestone](https://review.firstround.com/how-supabase-became-the-essential-infrastructure-for-the-ai-era-paul-copplestone-co-founder-ceo/): stance, owners, small proposals.
- [10 Habits PhDs Must Unlearn](https://www.ycombinator.com/library/ik-10-habits-phds-must-unlearn-to-build-a-startup), Francois Chaubard: 70%. [Later-stage advice](https://www.ycombinator.com/library/4q-later-stage-advice-for-startups), Sam Altman: delegation.
- [Managing Up](https://www.svpg.com/managing-up/), Marty Cagan (written for product managers in larger firms). [Applied Intuition](https://review.firstround.com/firsthand-applied-intuition/), Malhar Patel.
