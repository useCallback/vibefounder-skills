---
name: assessing-fundraise-readiness
description: Gives a raise, wait or do-not-raise verdict with the missing evidence and the single next proof to earn. Use when a founder asks "should I raise now or keep building", "is it time for a Series A", "am I ready to raise", "an investor emailed me, do I take the meeting", or "everyone else is raising". Not for choosing an amount (sizing-rounds) or building the schedule (planning-raise-calendars).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Assessing fundraise readiness

Raising too early burns a firm's first impression and stalls growth while the founder is in meetings. The test is whether money removes the real bottleneck and whether an honest case exists today.

## Light path

For "do I take this inbound investor meeting?" ask one question: are you in fundraising mode, meaning raising is your main job right now? If not, decline politely or keep it casual and short. Outside that mode, Paul Graham's rule is to take money only if it needs no convincing and no negotiation.

## Ask

- What already works, with dates and numbers, and what money would speed up.
- Cash, net burn (monthly costs minus monthly revenue), and months left.
- Customers: interviews, users, paying, kept, and how the last five arrived.
- The top three things limiting growth.
- What the last round promised and what was hit.

Do not fill gaps with guesses. A missing number is a finding.

## Procedure

1. Have the founder finish this sentence: "X is working, and $Y would let us do Z." If X is empty, mark the raise as an experiment and say so to investors.
2. Walk the evidence ladder and mark each rung met, weak or missing: five problem interviews; shipped product; paying customers; customers who stay; a repeatable way to get more.
3. Label the company. Type A can reach profit without this money. Type B cannot. Run `modeling-runway` if unknown.
4. List the three growth blockers. Mark which of them money fixes. If none, stop: verdict is wait.
5. Ask for the honest expert case: knowing this field, why is it a good bet? If the founder cannot argue it to themselves, it is not ready.
6. Check Mathilde Collin's three timing signals: confidence in the business, last milestone reached, and a new ambitious goal that needs resources.
7. Give the verdict, the weakest rung, and one next proof with a date.

Checkpoint: before "raise", confirm the founder can name what would make them stop.

## Decision rules

| Situation | Lean | Who |
|---|---|---|
| Can convince investors with facts today | Raise, whatever the calendar says | Graham |
| Product not yet wanted | Money buys time only; label it that way | Graham; YC |
| Money is the bottleneck, a rival is moving, or payroll risk is rising | Raise | Vanta's reasons for finally raising |
| Revenue grows well and none of those is true | Wait | Vanta raised its Series A at about $10M ARR (one company) |
| Each sale loses money | Fix before raising | House rule |
| Enterprise or biotech, proven founders | Raising before product can be legitimate | Andreessen |
| Most investors already said "too early" | Return to traction | Seed talks by Slidebean, Ralston |

**Wait long or raise early?** Conway says bootstrap as long as you can. Flora says never-ending bootstrapping stretches the pain, and Graham finds consulting worse than a short raise. Choose by the bottleneck test in step 4, not by temperament.

**Meet investors early or stay away?** Graham says avoid them until raising. Collin saw about five partners every 3 to 6 months. Build relationships early only if the list is small, the talk is not a pitch, and the founder can keep it casual. Otherwise stay away.

## Mistakes to check for

- Followers, waitlists or letters described as traction.
- "Others raised" as the reason.
- Growth that flattens because the founder is raising.
- Trying now "to see", which uses up the first meeting with those firms.
- Treating one excited investor as market evidence.

## International founders

Geoff Ralston notes that US-only funds usually want a US entity, while local investors may understand the company better. Settle that first with `choosing-us-structure`.

## Output

1. Verdict: raise / wait / do not raise equity.
2. Evidence ladder with dates and gaps.
3. Type A or B, months of cash, and the bottleneck money would fix.
4. One next proof, its date, and what happens if it fails.
5. If not raising equity: go to `funding-without-equity`.

## Stop and limits

If cash is under about six months and growth is slow, use `surviving-cash-crunches` first. Draft only; do not contact investors. The verdict is a judgement from the founder's facts, not investment advice.

## Sources

- [How to Raise Money](https://paulgraham.com/fr.html), Paul Graham: fundraising mode, type A and B
- [How to Convince Investors](https://www.ycombinator.com/library/98-how-to-convince-investors), Paul Graham: convince yourself first
- [Vanta's Path to Product-Market Fit](https://review.firstround.com/vantas-path-to-product-market-fit/), Christina Cacioppo: waiting, and reasons to stop waiting
- [The Founder's Guide to Discipline](https://review.firstround.com/the-founders-guide-to-discipline-lessons-from-fronts-mathilde-collin/), Mathilde Collin, Front: timing signals, early relationships
- [How Startup Fundraising Works](https://www.ycombinator.com/library/Il-how-startup-fundraising-works), Brad Flora, YC (YC created the SAFE): case against endless bootstrapping
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: bootstrap advice, enterprise exception
- [Most Founders Have Fundraising Backward](https://www.techstars.com/blog/founder-advice/most-founders-have-fundraising-backward-here-s-the-formula), Steve Walsh and [Are You Missing Out on Capital?](https://www.techstars.com/blog/founder-advice/are-you-missing-out-on-capital), Steve Walsh: order of work, readiness errors
- [Seed Funding](https://www.youtube.com/watch?v=4RAs9Y5wwDo), Slidebean CEO (promotes Slidebean): too-early pattern
- [Fundraising Fundamentals](https://www.youtube.com/watch?v=gcevHkNGrWQ), Geoff Ralston, YC: US entity point
