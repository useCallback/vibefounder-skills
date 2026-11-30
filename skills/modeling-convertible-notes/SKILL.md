---
name: modeling-convertible-notes
description: Calculates convertible note outcomes in a priced round, a sale and at maturity with interest, cap and discount, using a step-by-step calculation. Use when a founder asks "what does our capped note become", "what if we reach maturity without raising", "how much do note holders get if we sell", or "is the discount or cap used". Not for SAFEs (modeling-dilution) and not legal or tax advice.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Modeling convertible notes

A note is a loan that may become shares. Founders model the good round and forget the two other endings: a sale, and the maturity date with no round.

## Light path

Owed = principal × (1 + rate × years). $500k at 5% for one year is $525k. Compare the cap price and the discounted round price; many notes use the lower. Say which clause confirms it.

## Ask

- Signed note: principal, date, rate, simple or compound, maturity, cap, discount, sale clause, what "capitalization" includes, how holders vote.
- Fully diluted shares, pool, other instruments.
- Round and sale scenarios; cash expected at maturity.

Do not use a summary when the signed text exists.

## Procedure

1. Copy clause numbers for rate, conversion price, capitalization, sale and maturity.
2. Set `cap_includes_notes` and `pre_money_includes_notes` from the text. If unclear, run both ways and list it for counsel.
3. Collect the inputs in `references/calculation.md` and work its steps.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Run low, base and high rounds; low and high sale; maturity.
5. At maturity, list the four endings: extend, repay over time, convert at the cap, or pay on demand. Which can the holder force?
6. Check cash against the amount owed on that date.
7. Draft the extension question for holders at least six months early (house rule).

Checkpoint: the calculation's `existing_pct` plus notes plus new investor must equal 100.

## Decision rules

- Lower price means more shares. The calculation picks the lower of cap price and discounted price; change the reading if the document says otherwise.
- In a low sale, holders prefer repayment; in a high sale, conversion. The calculation shows which, as a group.
- Ranges in one source: interest 5 to 6%, discount 10 to 25%, maturity 18 to 24 months (dated, verify).
- Mixed SAFEs and notes: do not add results by hand. Ask counsel how each defines capitalization.
- Slidebean treats a SAFE as a simple note; Nathoo says no debt, interest or maturity. Follow the document and hers.
- A source says about 6x for a $7M cap against a $50M round; plain division gives about 7.1 before dilution. Do not reuse the 6.

## Mistakes to check for

- Forgetting interest shares.
- Cap divided by the wrong share count.
- Assuming holders cannot demand payment.
- Ignoring a sale multiple in the note.
- Leaving the pool increase out of the round. This calculation does not model it.

## International founders

Interest, withholding and usury rules differ by country. Nathoo sees notes more often outside the US. Use local counsel.

## Output

| Scenario | Owed | Price and basis | Note % | Existing % | New % |
|---|---|---|---|---|---|

Then sale and maturity tables, the clause that changes results most, not-modeled list, and counsel questions.

## Stop and limits

Stop for secured notes, default notices, compounding, warrants, preferred conversion, or an overdue maturity; those go to counsel. Not reviewed by a lawyer or CPA. Never promise holders anything.

## Sources

- [Decoding Equity and Convertible Notes](https://www.youtube.com/watch?v=njx09wXb9o0), Slidebean CEO: note ranges, maturity endings
- [Understanding SAFEs and Priced Equity Rounds](https://www.youtube.com/watch?v=Dk6JNTDec9I), Kirsty Nathoo, YC CFO: SAFE is not debt; notes outside the US
- [The 16 Commandments of Raising Equity in a Challenging Market](https://a16z.com/the-16-commandments-of-raising-equity-in-a-challenging-market/), a16z Capital Network, 2023: discount ranges and deferred pricing
