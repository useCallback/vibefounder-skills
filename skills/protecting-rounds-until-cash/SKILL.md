---
name: protecting-rounds-until-cash
description: Builds a closing-risk board from verbal yes to wired money and a plan that works if every unsigned deal fails. Use when a founder asks "term sheet signed, can I stop fundraising", "the investor added a condition before wiring", "our big customer is about to sign, can we plan on it", or "what if this deal falls through". Not for legal advice on whether a document binds.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Protecting rounds until cash

Deals fail after signatures. The damage comes from what the company did in between: hired, declined others, stopped selling.

## Light path

One pending deal: set it to zero, compute the cash-out date without it, and list spending that must wait. Stop.

## Ask

- Each investor or customer: amount, stage, remaining conditions, approver, promised date.
- Exclusivity or no-shop terms (promise not to talk to others) and their dates.
- Cash, net burn, and every plan that depends on an unsigned yes.

## Procedure

1. Classify each: verbal, signed, legally committed (counsel confirms), wired.
2. List remaining approvals with name and date. Include parent companies, regulators and other investors.
3. Merge linked promises. If A waits for B, they are one dependency.
4. Recompute runway with all unsigned items at zero and closing at two to three times the promised time. Use `modeling-runway`.
5. Hold new hires, leases and announcements until wired.
6. Keep alternatives warm as far as exclusivity allows. Name backup order.
7. Ask current holders about a bridge before it is an emergency.
8. Expect a late change request. Write now what you will accept, trade or refuse.
9. Ask explicitly for the missing step, with a date.

Checkpoint: days of safety = cash ÷ daily net burn − days to expected wire. If negative, plan B starts today.

## Decision rules

- A signed term sheet is not cash; counsel says which parts bind.
- A strategic investor's promised business is not revenue. Zhang (Airwallex) describes a partner expected at $1B of volume producing under $1M.
- Zhang also describes a fund withdrawing after signing, another wiring about five months late, and a planned lead ending after trouble at another company. One survivor's story, useful as a list of ways to fail.
- Founders told Graham that deals take two to three times the expected time (2009).
- Real leverage is not needing the deal. Do not bluff.
- Move slow organizations off the critical path.

**Take the first fair offer or compete?** Graham (2006) says take the first reasonable one; Altman says create competition. Compete until one acceptable offer exists, then close it.

## Mistakes to check for

- Declining everyone else after a verbal yes.
- Committee approval read as final when a parent can veto.
- Hiring ahead of the wire.
- Receiving investment money in a personal account before paperwork.
- Growth plan that needs one partnership.
- Team morale tied to one closing date.

## International founders

Cross-border approvals, bank checks and foreign-investment reviews add time. Ask the bank and counsel for the document list before the closing week.

## Output

| Source | Amount | Stage | Remaining condition | Approver | Date | If it fails |
|---|---|---|---|---|---|---|

Plus zero-deal runway, spending holds, backup order, requests to draft, and the trigger date for plan B.

## Stop and limits

Binding effect, exclusivity, wires and sanctions go to counsel and the bank. Verify wire details by a known phone number. Never move money. Not reviewed by a lawyer.

## Sources

- [Airwallex interview](https://www.youtube.com/watch?v=-srgTgUgCgw), Jack Zhang, CEO: failed and late closings
- [The Hardest Lessons for Startups to Learn](https://www.ycombinator.com/library/8w-the-hardest-lessons-for-startups-to-learn), Paul Graham: do not depend on deals
- [What Startups Are Really Like](https://paulgraham.com/really.html), Paul Graham: time multiple from founders
- [Later-Stage Advice for Startups](https://www.ycombinator.com/library/4q-later-stage-advice-for-startups), Sam Altman: deal rules, competition
- [The 18 Mistakes That Kill Startups](https://www.ycombinator.com/library/8t-the-18-mistakes-that-kill-startups), Paul Graham: first reasonable offer
- [A Fundraising Survival Guide](https://paulgraham.com/fundraising.html), Paul Graham: deals fall through
