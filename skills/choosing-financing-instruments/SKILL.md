---
name: choosing-financing-instruments
description: Compares SAFEs, convertible notes, priced rounds, insider bridges, venture debt and structured rounds for one situation and prepares counsel questions. Use when a founder asks "SAFE, note or priced round", "what is a convertible note", "investor sent a 70-page agreement", "is a structured up round better than a down round", or "should we take venture debt". Not for drafting or legal advice.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Choosing financing instruments

Founders pick an instrument by its name and find later what happens at maturity, in a sale, or when the next price is low. Compare those three moments first.

## Light path

Small amount before a priced round, US company, standard form: a SAFE (right to future shares; not a loan) is usually simplest. State its post-money ownership with `modeling-dilution` and stop.

## Ask

- Amount, speed, country and entity, investor type.
- Next priced milestone and when.
- Existing SAFEs, notes, preferences, debt.
- The actual document, not its summary.

## Procedure

1. State need, date, and what removes the uncertainty about price.
2. Fill the table: control rights, speed, maturity, interest, low-price outcome, sale outcome, effect on next round.
3. Run the numbers: SAFEs in `modeling-dilution`; notes in `modeling-convertible-notes`; preferences with the waterfall in `explaining-term-sheets`.
4. Mark rights that survive conversion.
5. Choose the simplest clean option; write why others lost.
6. List counsel questions by clause.

Checkpoint: read pre-money or post-money from the document itself. Old talks use pre-money SAFEs; the current YC form is post-money (verify).

## Decision rules

| Situation | Lean | Source |
|---|---|---|
| Small round before product, speed matters | Standard SAFE | Flora (YC made the SAFE) |
| Investors need debt form, or local law suits it | Note, with maturity planned | Nathoo: notes more common outside the US |
| Milestone near, insiders aligned | Deferred price can work | a16z |
| Large gap, years to exit | Clean flat or down round over a structured up round | a16z |
| Board-level lead | Priced round | NFX |
| Small check, long custom paper | Company counsel's short form; be ready to walk | Graham: a 70-page agreement ended one deal |
| Revenue and assets support it | Debt, after reading covenants (promises that can trigger default) | Conway, Andreessen caution |

- SAFE standard form: no interest, maturity, or board seat; check information rights (verify).
- Note figures in sources: interest 5 to 6%, discount 10 to 25% or 20 to 30%, maturity 18 to 24 months. Dated.
- Resist multiple preferences, full participation and full ratchet, which reset prices against you. Later investors ask for the same.
- Cap and discount together: read which applies. Avoid mixing notes and SAFEs.
- YC-linked sources praise SAFEs; a16z warns that delayed pricing can misalign and spoil later rounds. Separate by size and stage: small early sum versus large late gap.

## Mistakes to check for

- A cap read as today's valuation or as "no dilution".
- Maturity ignored.
- Non-accredited investors in a US round. Graham warned of later trouble; ask counsel.
- An investor's lawyer new to startups.
- Slidebean calls a SAFE a simple note. Nathoo: it is not debt. Use hers.

## International founders

SAFE and accredited-investor rules are US ones. YC says companies elsewhere often raise priced rounds first. Check local law, tax and enforceability before copying a US form.

## Output

Comparison table, recommended option to discuss, modeled low/base/high outcomes, rights that survive, and clause questions for counsel.

## Stop and limits

Not reviewed by a lawyer or CPA. Securities law, tax and enforceability are counsel's decisions. Never sign or send.

## Sources

- [How Startup Fundraising Works](https://www.ycombinator.com/library/Il-how-startup-fundraising-works), Brad Flora, YC (YC created the SAFE) and [SAFE documents](https://www.ycombinator.com/documents), YC: SAFE features and forms
- [Understanding SAFEs and Priced Equity Rounds](https://www.youtube.com/watch?v=Dk6JNTDec9I), Kirsty Nathoo, YC CFO and [Startup Mechanics](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics), Kirsty Nathoo, YC CFO (2017; older pre-money SAFE example): post-money SAFEs; the 2017 talk uses the older form
- [The 16 Commandments of Raising Equity in a Challenging Market](https://a16z.com/the-16-commandments-of-raising-equity-in-a-challenging-market/), a16z Capital Network, 2023: notes, recaps, structured rounds
- [How to Fund a Startup](https://paulgraham.com/startupfunding.html), Paul Graham and [A Fundraising Survival Guide](https://paulgraham.com/fundraising.html), Paul Graham: angel terms, inexperienced lawyers
- [How to Run an Early Stage Board Meeting](https://nfx.com/post/how-to-run-board-meetings-early-stage), Omri Drory, NFX: leads prefer priced rounds
- [The New Funding Landscape](https://paulgraham.com/superangels.html), Paul Graham: caps and signalling
- [How to Raise Money lecture](https://www.ycombinator.com/library/dV-how-to-start-a-startup-how-to-raise-money), Marc Andreessen, Ron Conway, Parker Conrad: debt and covenants
- [Decoding Equity and Convertible Notes](https://www.youtube.com/watch?v=njx09wXb9o0), Slidebean CEO: note ranges
