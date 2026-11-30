---
name: modeling-dilution
description: Models founder ownership after post-money SAFEs, MFN SAFEs, option pools, accelerator deals and a priced round using a step-by-step calculation. Use when a founder asks how much they will own, what a valuation cap or discount costs, how SAFEs convert, whether to stack SAFEs, "is my cap table still fundable", or what an accelerator deal such as YC's does to the cap table. Not advice on whether to sign and not for notes with interest (modeling-convertible-notes).
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Modeling dilution

Founders read a cap table that does not show unconverted SAFEs and think they own more than they do. This skill computes the converted table instead of adding percentages by eye.

## Light path

One post-money SAFE, no round planned: ownership before new money is amount ÷ post-money cap. $500k at a $5M cap is 10%. Say that the next round and any pool increase dilute everyone further. Stop there.

## Ask

- Fully diluted shares by holder; issued options and unissued pool separately.
- Every SAFE or note with amount, cap, discount, MFN (right to adopt better later terms) and **pre- or post-money**.
- Planned investment, pre-money valuation, pool target after the round.
- Side letters and pro rata (right to keep one's percentage).

A valuation cap is a ceiling used for conversion. It is not today's valuation. A cap and a discount in one document: check that document's wording; the calculation uses the better price for the investor.

## Procedure

1. Read the actual documents if available. If a term conflicts with the summary, use the document and say so.
2. Collect the inputs listed in `references/calculation.md`. Count issued options as holders. For MFN, put a cap in `mfn_cap` only if the holder adopted it.
3. Work every step in `references/calculation.md`. Do not use shortcuts.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Run low, base and high valuations, plus one case without the newest SAFE. In the low case set the round below the caps.
5. Keep a ledger beside the legal table: each SAFE's percent before new money, and the running total.
6. Compare the founders' total with the warning bands below.

Checkpoint: the table totals 100% and the new investor holds investment ÷ post-money.

**Accelerator deal:** use current terms the founder pastes. Reported YC structure, to be confirmed at https://www.ycombinator.com/deal: $125,000 on a post-money SAFE for 7% (cap about $1,785,714) plus $375,000 uncapped with MFN. Model the MFN part twice: at round price, and with the lowest cap sold later.

## Decision rules

- SAFEs issued separately add up. $2M at a $6M post-money cap is a third before any new investor.
- With post-money SAFEs, each new SAFE dilutes existing holders, not earlier SAFE holders.
- A pool increase inside the pre-money lowers the round price, so founders pay for it.
- Round price below the cap: the SAFE takes more than its cap percent. Do not stop at the cap case.
- Raising at a low cap may still beat not raising. Show the tradeoff; do not decide.
- Board approval is needed to issue SAFEs, and money counts only when it arrives.

Warning bands (opinions, dated): Graham, under 15% sold in the first phase, up to 25% in the second, and a Series A gets harder past about 40% sold in total. Ralston's or Slidebean's talks: seed 10 to 20%, uneasy at 30%; Series A 20 to 25%. Conway: 40% in an angel round can leave founders under 5% in the end. Andreessen skipped a company that outsiders owned about 80% of.

**NFX says seed funds want 10 to 30%; Graham's limit is 25% for the phase.** Both fit only if one lead takes most of it. Ask who.

**Old talks.** The 2017 YC lecture and Graham's essays use pre-money conversion. Post-money behaviour in `references/calculation.md` is the authority for post-money SAFEs. A Ralston talk calls $1M on a $4M post-money cap 20%; the correct figure, which he also gives later, is 25%. Additive shortcuts ("25% then 20% is 45%") are wrong: the later round dilutes the earlier part too.

## Mistakes to check for

- "We own 92.5%" while SAFEs already sold 15%.
- Pool counted twice, or the top-up forgotten. Pools of about 10%, up to 15%, are common after a round (verify).
- Many small holders with signature rights.
- A first price the next round cannot beat.
- Yearly employee grants left out. Later-stage check: grants ÷ company value, repeated with the value down by two-thirds. AppLovin's CEO notes 3% then becomes nearly 9 to 10% (public-company example).

If using YC's online SAFE sender, read its terms first: they licence submitted inputs to YC for uses including an investor database and marketing.

## International founders

YC says companies outside the US often raise priced rounds first, and Nathoo sees notes there more often. Local share classes and pools are not modeled.

## Output

Before/after table; three scenarios; SAFE ledger; the input that moves founders most; what is not modeled; questions for counsel.

## Stop and limits

Refer out: pre-money SAFEs, warrants, secondary sales, pro rata exercises, non-standard clauses, non-US instruments. Notes with interest: `modeling-convertible-notes`. Exit payouts: `explaining-term-sheets`. Not reviewed by a lawyer or CPA.

## Sources

- [SAFE documents](https://www.ycombinator.com/documents), YC and [The YC Deal](https://www.ycombinator.com/deal), YC: current forms and terms
- [Understanding SAFEs and Priced Equity Rounds](https://www.youtube.com/watch?v=Dk6JNTDec9I), Kirsty Nathoo, YC CFO: post-money conversion and worked example (checked example)
- [How to Fund a Startup](https://paulgraham.com/startupfunding.html), Paul Graham and [How to Be an Angel Investor](https://paulgraham.com/angelinvesting.html), Paul Graham: worked tables (checked examples)
- [How to Raise Money](https://paulgraham.com/fr.html), Paul Graham and [Startup Investing Trends](https://paulgraham.com/invtrend.html), Paul Graham: sale bands, Series A pressure
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: norms and broken tables (Conrad, Conway, Andreessen)
- [The Hacker's Guide to Investors](https://paulgraham.com/guidetoinvestors.html), Paul Graham: signature story
- [The Seasons of Fundraising](https://nfx.com/post/fundraising-seasons), Omri Drory, NFX: investor ownership wishes
- [Fundraising Fundamentals](https://www.youtube.com/watch?v=gcevHkNGrWQ), Geoff Ralston, YC and [Seed Funding](https://www.youtube.com/watch?v=4RAs9Y5wwDo), Slidebean CEO (promotes Slidebean): round bands
- [Startup Mechanics](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics), Kirsty Nathoo, YC CFO (2017; older pre-money SAFE example): 2017, older pre-money SAFE
- [Legal and Accounting Basics](https://www.ycombinator.com/library/db-how-to-start-a-startup-legal-and-accounting-basics-for-startups), YC lecture: approvals
- [AppLovin interview](https://www.youtube.com/watch?v=dlPCz8Jwypw), AppLovin CEO: equity burn
- [How Startup Fundraising Works](https://www.ycombinator.com/library/Il-how-startup-fundraising-works), Brad Flora, YC (YC created the SAFE) and [SAFE sender terms](https://www.ycombinator.com/safe-terms-of-use.html), YC: SAFE use and sender terms
