---
name: preparing-83b-election
description: Calculates the 83(b) deadline and prepares a Form 15620 worksheet, adviser brief and proof-of-mailing packet for founder stock that vests. Use when a founder says "when is my 83(b) due", "do I need an 83(b) outside the US", "I early exercised options", "check my 83(b) proof", or "I missed the 83(b) deadline". Not for deciding whether to elect or sending the form.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
  rules-checked-at: "2026-11-30"
---

# Preparing an 83(b) election

An 83(b) election asks the IRS to count unvested stock as income now, when its value is low, instead of at each vesting date. The time limit is 30 days after transfer. Founders lose it by counting from formation, or by assuming a service filed it.

## Light path

"When is it due?": ask for the transfer date on the signed stock agreement, work `references/calculation.md`, give day 30 and the days left.

## Ask

Transfer date and the document proving it; vesting terms; quantity; value and price per share with their basis; founder's tax residence, US citizenship or green card (yes or no), and US visits; who receives the shares if not the founder; what has been filed and proof. Do not ask for a taxpayer number; box 1 needs one, so the founder adds it or asks the adviser what to do if none exists.

## Procedure

1. If 30 days or fewer remain, do this before any other company task.
2. Confirm the stock is subject to vesting (unvested). If it is fully vested, ask counsel whether an election has any purpose.
3. Separate three dates: formation, board approval, **transfer**. Use transfer. If documents disagree, stop for counsel and plan for the earliest.
4. Work the date and box steps in `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Send the adviser brief the same day. Do not wait for a bank account or EIN; ask whether either matters.
6. If the founder chooses to file, prepare the worksheet. Founder and adviser check, founder signs and mails.
7. Collect the proof packet and store it in the company vault.

## Worksheet (Form 15620, Rev. 4-2025)

| Box | Content |
|---|---|
| 1 | Name and address; taxpayer number added privately |
| 2 | Shares and class |
| 3, 4 | Transfer date; tax year containing it |
| 5 | What ends the right to the shares, and until when |
| 6 | Value per share, quantity, total. Ignore restrictions that will lapse |
| 7 | Price per share, quantity, total |
| 8 | Box 6 total minus box 7 total |
| 9 | Company details, optional |

- The form is voluntary; a written statement meeting Reg. 1.83-2 also works.
- Mail to the IRS office where the person files returns. A founder who has never filed must ask the adviser for the address; do not guess.
- Copy to the company, and to the stock holder if different.
- If day 30 is a weekend or legal holiday, the next working-day postmark counts. The calculation moves weekends only. House rule: plan to mail within 10 days and never use the extra day.
- An election is hard to undo: only with IRS consent, for a mistake of fact, requested within 60 days of learning of it. A fall in value is not such a mistake.

## Decision rules

- Stock sold at about its par value before value is added makes box 8 small (Stripe Atlas with Orrick). Value comes from evidence, not from this skill.
- If no election is made, each vesting date can create income on the rise in value, and possible payroll duty for the company (same source). Show this arithmetic only with the founder's numbers: vested shares x (value at vesting - price).
- YC's CFO and General Counsel say investors and buyers ask for proof and deals have failed without it. That is a deal risk even where tax seems to be zero.
- **Non-US founder.** Sources do not say whether a nonresident with no US tax must file. Branch: likely to become a US taxpayer or raise US money: adviser question is urgent; no US plan: still ask, and also ask home-country counsel how stock is taxed there.
- Early exercise of unvested options starts its own 30 days.

## Mistakes to check

- Provider dashboard says "complete" but no mailing receipt exists.
- A copy kept but not signed.
- One co-founder filed, another did not.
- Later grants, transfers or restructurings treated as covered by the first election; ask counsel each time.

## Proof packet

Signed copy; mailing receipt with date; any IRS stamped return copy; company copy receipt; stock agreement; payment proof; one index page with founder name and share count. No full taxpayer numbers in shared folders.

## Output

Dates and days left; worksheet; adviser brief; proof checklist with missing items; "Decision due now, not an instruction to elect. Not reviewed by a lawyer or CPA."

## Stop and refer

Past the calculated date; value disputed; different class or converted shares; spouse or trust holder; existing foreign company exchange; more than one tax residence. Do not suggest backdating or a new date.

## Sources

[IRS Form 15620 and instructions (Rev. 4-2025)](https://www.irs.gov/pub/irs-pdf/f15620.pdf): boxes, mailing, weekend rule. [26 CFR 1.83-2](https://www.law.cornell.edu/cfr/text/26/1.83-2): limit, content, copies, revocation. Both checked 2026-11-30. [Equity for founders, Stripe Atlas with Orrick](https://stripe.com/guides/atlas/equity): reason and consequences. [YC, Kirsty Nathoo](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics) and [Nathoo with Carolynn Levy](https://www.ycombinator.com/library/db-how-to-start-a-startup-legal-and-accounting-basics-for-startups): proof and deal risk. [Craig Jacoby, Cooley, 2024](https://www.techstars.com/blog/founder-advice/8-legal-to-dos-before-your-first-investment): pre-investment checklist.
