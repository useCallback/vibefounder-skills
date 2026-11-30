---
name: planning-enterprise-close
description: Produces a stakeholder map, champion test, dated backward close plan with owners and slack, procurement pack and contract-edit triage for a large deal. Use when a founder says they said yes what still has to happen, map the buyers, get this through procurement, which redlines matter, the CFO asked what they are signing. Not for small self-serve deals (closing-first-deals) or legal advice.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
---

# Planning enterprise close

A verbal yes is not a signature. Reducto had three such yeses that still needed work. This finds every gate early and runs them in parallel.

## Light path

List the missing gates, the actual signer, and three questions for the champion today. Calculate the dates if there is a target date.

## Ask

- Deal size, people met, what each said, target date, pilot status.
- Last similar purchase at this buyer: who approved, which steps, how long.
- Your real readiness: security papers, insurance, entity. Never claim a certificate you do not hold.

## Procedure

1. Map people: economic buyer (controls money), technical, security, legal, procurement, user, opponent, signer. Mark met / unmet and support / unknown / against.
2. Test the champion (rules below).
3. See affected people privately before any group decision. Resolve concerns, show a prototype, use the group meeting to confirm agreement.
4. Before the pilot, ask target date, procurement, security and legal owners, and normal duration.
5. List gates with days, owner, dependencies. Calculate start-by dates, slack and feasibility with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
6. Start long gates now: security questionnaire, data protection, vendor forms.
7. Write a plain description: what it does, what it does not do, how it differs. Vague text can earn a higher-risk review.
8. Prefill forms. Send an editable contract; ask if their paper is quicker. Put scope and dates in the order form.
9. Give the champion a forwardable summary: scope, price, dated benefit.
10. Triage edits: company-ending, important, annoying. Accept harmless ones, settle important ones on a live call, with your lawyer.
11. Send the signer short bullets before routing. Fix the next meeting before ending each one.
12. Build the implementation plan before signature (`preparing-enterprise-rollouts`). Start work only after signing.
13. Reforecast after each gate.

## Decision rules

- **Champion** (Cranney): influence, ability and wish to sell for you in the closed room. A coach informs; a supporter only votes. No champion, no deal.
- **Delay or dead?** A champion still enthusiastic and active suggests a process delay; a quiet one suggests a hidden no. Answer preference: yes best, no second, maybe worst.
- **Edits.** YC sources: reject unlimited liability and clauses giving away product IP, be flexible on others. Snowflake lengthened its licence because it held customer data. Separator: your data-risk exposure. Counsel decides.
- **Revision rounds:** five or six is a process problem (Bosmeny). He skips small fights, Abel picks battles; both use lawyers.
- **Duration:** Abel gave about 30 days after engagement in one talk and 3-4 months in another. Ask this buyer.
- **Backlog:** ask whether a separate services contract can be handled sooner while the technology contract clears.
- **Size cap:** some buyers limit a deal near 20% of vendor revenue (Abel). Ask if that is hard.
- **Insurance demands:** answer with real exposure.
- **Certificates:** SOC 2, HIPAA, ISO 27001 can take months; begin early if buyers require them (verify).
- **RFP** written without you: see `choosing-competitive-strategy`.
- **Team use is not purchase.** Canva saw 5,000 users in one firm while an early enterprise offer was weak. Separate user love from authority. Cagan: open opposition is hard to reverse, fight few battles. Do not bypass required controls.
- **Visit in person** when the deal justifies it. Capacity limits may be mentioned only if true.

## Mistakes to check for

- Verbal yes booked as won. No finance ROI (`building-business-cases`).
- PDF contract; unknown signer; business unit that cannot pay you directly.
- "Better than X" sending the buyer to a preferred vendor.
- Many NDA rounds. Judging a contract by word count.

## Examples

Reducto, a Fortune 10 deal: 154 days and 20+ hours of meetings. GitHub lost a bank over access controls. Abel lost about a month when a CFO signer did not understand the deal.

## International founders

In Japan, a physical apology to procurement recovered a Snowflake meeting. Ask local advisers about hierarchy and signing customs rather than copying.

## Output

Stakeholder map; champion verdict with evidence; dated plan from the calculation; procurement pack (description, forms list, summary, signer bullets); redline table for counsel; no-work check; today's questions.

## Stop

- Not reviewed by a lawyer. Organise and prepare questions; never accept, sign or send.
- If days short is above zero, move the date or remove a gate with the buyer; do not hide it.

## Sources

- [Tom Blomfield, YC](https://www.ycombinator.com/library/Mo-the-sales-playbook-for-founders) and [Pete Koomen, Optimizely](https://www.ycombinator.com/library/LF-enterprise-sales-for-founders) - gates, edits; [Adit Abraham, Reducto](https://review.firstround.com/reductos-path-to-product-market-fit/) - long deal
- [Mark Cranney, a16z Field Sales Boot Camp](https://a16z.com/go-to-market-boot-camp-for-startups-field-sales/) - champion test; [Chris Degnan, ex Snowflake CRO (First Round)](https://review.firstround.com/executive-function-chris-degnan-cro-snowflake/) - Snowflake contract and Japan
- [Jen Abel, enterprise sales](https://www.youtube.com/watch?v=YS9In813jJ0) and [Jen Abel, founder-led sales](https://www.youtube.com/watch?v=969dwgu98qc) - procurement, signer; [Tyler Bosmeny, How to Sell](https://www.youtube.com/watch?v=xZi4kTJG-LE) - redlines
- [Marty Cagan, SVPG: Thriving in Large Companies](https://www.svpg.com/thriving-in-large-companies/) and [Cameron Adams, Canva](https://review.firstround.com/canvas-path-to-product-market-fit-2/) - consensus, user love versus authority
