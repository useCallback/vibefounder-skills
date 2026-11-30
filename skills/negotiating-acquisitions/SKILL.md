---
name: negotiating-acquisitions
description: Builds an acquisition term checklist beyond price, models each founder's payout with re-vesting and top-up under buyer price scenarios using a step-by-step calculation, and drafts a decline-risk memo. Use when a founder asks "what besides price should we negotiate", "model my payout if I re-vest", "what if we say no", or "they want my stock back on a vest". Not for whether to meet (deciding-acquirer-meetings) and not legal, tax or securities advice.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Negotiating acquisitions

Founders anchor on the headline price. In stock-heavy deals much of it can depend on staying for years and on the buyer's share price.

## Light path

Ask: how much at closing, how much re-vested, over how long, and what happens if I am fired without cause? Present four numbers and stop.

## Ask

- Offer document or summary, buyer stock type and lock-up, each founder's share after preferences.
- Re-vesting terms, top-up, escrow, earnout, acceleration.
- Who leads the product after. Whether each founder wants to stay.
- Engineers to keep. The real alternative if declined.

## Procedure

1. Write the decline case: they buy a rival or build. Ask whether a simple bundled version would be enough.
2. Write the accept case: cash, distribution, next work.
3. Compute shares after preferences with the waterfall in `explaining-term-sheets`.
4. Work the steps in `references/calculation.md` for low, base, high buyer price.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Ask who founders report to and who runs the combined product.
6. Draft a joint roadmap during diligence; settle disputes before final terms.
7. Ask what would speed you up, often engineers, and what process would slow you down.
8. Negotiate separate terms for the founder who stays and the one who goes.
9. Model engineers' retention apart from price.
10. Agree integration pace and early leadership moves.

Checkpoint: the payout table shows value if the founder leaves before the first vest. Show it in the memo.

## Decision rules

From Arora (Palo Alto Networks, described for his deals; verify for any offer):

- Founders put about half their stock back on a three-year vest; the buyer adds 25 to 40% on top depending on economics. The host's recap says up to 30%; use Arora's figure.
- Some engineers are re-vested, aiming at a three-year hold.
- Buyer stock may have a two-year no-sale period.
- Acquired founders are placed above the buyer's team. Large grants are easiest inside the deal, so ask then.
- One founder often works harder; vesting may reflect that.

Other rules:

- Intuit kept Credit Karma's CEO and changed Mailchimp's leader, whose founder wanted out. Founder intent is the condition.
- Arora preferred buying a startup to a nine-month, 60-engineer build because the rival would keep moving.
- Not every no is wrong: Excite declined Google at a price remembered as $350,000 or $1M.

## Mistakes to check for

- Headline price as payout.
- Roadmap fights after signing.
- Equal vesting for unequal commitment.
- Lock-up ignored in the price scenario.
- Earnout milestones the buyer controls.

## International founders

Tax on re-vested stock and cross-border stock differ by country and the sources do not cover it. Get advisers in each country before signing.

## Output

| Item | Founder A | Founder B | Evidence | Counsel question |
|---|---|---|---|---|

Plus payout scenarios, term checklist, joint roadmap draft, decline-risk memo, engineer retention list.

## Stop and limits

Not reviewed by a lawyer or CPA. Securities, tax, fiduciary duty, employment and antitrust go to counsel. Do not reply, sign or disclose. Probabilities are guesses.

## Sources

- [Interview with Nikesh Arora](https://www.youtube.com/watch?v=yco9JP0PyLM), CEO, Palo Alto Networks: deal mechanics and vesting
- [Interview with Sasan Goodarzi](https://www.youtube.com/watch?v=uQaipciNW5o), CEO, Intuit: integration and leadership
- [Don't Be Afraid to Fail](https://www.youtube.com/watch?v=y5TUBhGp7Y8), Vinod Khosla: Excite example
