---
name: auditing-corporate-records
description: Produces a pass, fail or unknown register of company records before fundraising or sale, reconciles shares to the cap table and matches every contributor to a signed IP assignment. Use when a founder says "check my data room", "what would kill diligence", "does my cap table match", "we never papered the repurchase", or "are our stock documents complete". Not for fixing documents or legal opinions.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Auditing corporate records

Investors check papers when there is no time left to repair them. This finds missing signatures, payments and assignments early. ("Diligence" is the buyer's or investor's check of the company.)

## Light path

For a quick check, ask five things: is all founder stock signed and paid; 83(b) proof for each founder; an IP assignment from everyone who touched code or brand; cap table equal to signed records; tax returns filed. Report only gaps.

## Ask

Entity name and state on the charter; founding and share events; list of everyone who worked on product or brand, including one-day freelancers, interns and customer support; folder listing. Ask for file names and yes/no facts, not identity documents, SSNs or bank numbers.

## Procedure

1. Inventory each item below with file name, date, signer, proof of payment. Mark pass, fail or unknown.
2. Confirm the company is the type everyone thinks it is: charter, tax form and cap table must agree.
3. List contributors from code history, design files, invoices and chat. Do not rely on payroll only.
4. Work the checks in `references/calculation.md`. Multi-class or complex tables: use it per class and send the result to counsel.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Open every "signed" document and look for the signature and date.
6. Trace share purchase and repurchase money to a bank entry.
7. Rank defects and write the counsel packet.

**Inventory:** charter and amendments; bylaws; board and stockholder consents; stock purchase agreements; payment proof; 83(b) proof; IP assignments; option plan, grants and approvals; offer letters; contractor agreements; SAFEs and notes; state registrations; tax returns and Form 5472 ledger; privacy policy and terms; trademark and patent filings; domain ownership.

## Decision rules

| Defect | Default rank (house rule; counsel sets the final one) |
|---|---|
| 83(b) not filed in time | Unfixable |
| Contributor unreachable or refuses assignment; shares issued beyond the authorized number; wrong entity conversion | Costly |
| Unpaid repurchase of unvested shares | Costly, and grows with value |
| Unsigned copy where the signer is available; missing folder item | Easy |

- Equity should depend on a signed IP assignment first (YC, Cooley).
- Repurchase of unvested stock must be approved, papered **and paid**, even when tiny. One example: 3 million shares for $30 could become very expensive if unpaid.
- Founder emails are not board approval.
- A domain purchase is not a trademark search. Consider asking counsel about a provisional patent before public disclosure.
- A role change needs new papers. One intern became a technical chief with none.

## Mistakes to check

- Dating a document earlier to "fix" it. Never. Record the true signing date and ask counsel how to cure.
- Marking pass because a template exists.
- Counting promised options as issued.
- Forgetting founders who left.

## International founders

Check with a local lawyer that an assignment signed abroad is valid there and covers future work and moral rights. The source only says to seek local advice. Earlier foreign company or employer: also run `checking-founder-ip`.

## Output

1. Register: item, status, evidence, rank, fix owner, due date.
2. Contributor matrix: person, work, dates, agreement, assignment, status.
3. Cap table reconciliation and differences.
4. Top five defects in plain words.
5. Counsel packet: facts, documents, questions. "Not reviewed by a lawyer."

## Stop and refer

Disputed ownership, missed election, invalid issuance, regulator or employer claim, deal already signed. Do not contact former contributors; draft a message for the founder and counsel.

## Sources

[Craig Jacoby, Cooley, 2024](https://www.techstars.com/blog/founder-advice/8-legal-to-dos-before-your-first-investment): checklist. [Equity, Stripe Atlas with Orrick](https://stripe.com/guides/atlas/equity): stock papers. [Kirsty Nathoo, YC](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics) and [Nathoo with Carolynn Levy](https://www.ycombinator.com/library/db-how-to-start-a-startup-legal-and-accounting-basics-for-startups): diligence failures. [Employment, Stripe Atlas with Orrick](https://stripe.com/guides/atlas/employment): worker papers.
