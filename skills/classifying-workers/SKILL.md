---
name: classifying-workers
description: Prepares a factor table and paperwork checklist for a worker who may be an employee or a contractor, in the US or abroad, with questions for local counsel. Use when a founder says "is my developer in Brazil a contractor", "what do I collect before the first hire", "can I pay only in equity", or "W-9 or W-8 for my freelancer". Not for deciding legal status.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Classifying workers

Calling someone a contractor does not make it true. Wrong status brings unpaid payroll tax, penalties and unclear IP. The table organizes evidence; counsel decides.

## Light path

For one worker, ask where they work, who controls hours and method, and whether the work has an end. Give the three missing facts and the document list.

## Ask

Person's work country and state; general work-permission fact (no documents); paying entity; task and length; hours, place, tools; who supervises and how often; other clients; pay method, equity; existing contract; access to code; US travel. No SSN, passport or bank data.

## Procedure

1. Write the work place first. It selects the law; the company's place does not replace it.
2. Fill the table. Put the **contrary** facts in the same row.
3. Do not add a total. A score cannot decide.
4. Mark high, medium or low concern with a reason.
5. Pick the candidate route: employee through local payroll, employer-of-record provider, contractor, or stop.
6. Build the document list and assign owners.
7. Send questions to counsel in the work place and a US CPA.
8. Recheck after any change: more hours, manager, full-time, travel, equity.

## Factor table

| Area | Points toward contractor | Points toward employee |
|---|---|---|
| Control of work | Sets hours and method; defined project | Daily management, set hours |
| Money | Own tools, own risk, several clients, invoice | Regular pay, company tools |
| Relationship | Ends with the project | Open-ended, benefits, core role |
| Evidence | Contract matches practice | Contract says one thing, calendar shows another |

No safe harbour: no fact or number of clients guarantees the result (Stripe Atlas with Orrick).

## Documents

- Everyone who touches code or brand: signed IP assignment and confidentiality **before work**; equity only after it. See `auditing-corporate-records`.
- Contractor: scope, deliverables, invoice, payment and end terms, local tax responsibility.
- US employee: offer letter, work authorization check, tax forms, payroll, state registration, workers' compensation insurance.
- Founders are normally workers too: ask counsel about minimum wage; an unpaid founder is a risk.
- Foreign person: see `preparing-w8-form`. Overseas contractors generally do not get a 1099 per the sources; W-8BEN is kept as a record. Verify both with a CPA, and never collect a W-8 from a person who works inside the US without advice.

**Forms are uncertain in sources.** Atlas says new hires give W-9 and contractors get 1099-MISC. These look dated or imprecise. Ask an accountant for today's forms.

## Decision rules

- Equity as the only pay raises wage-law questions. Stop.
- Use a payroll provider. YC says founders must never do payroll themselves; Atlas mentions tiny companies doing it. Separator: if one tax can be missed, use the provider.
- Register, insure and pay payroll taxes from the first wage.
- A non-US person working entirely abroad may fall outside US employment tax, but local law, social charges, treaty and permanent establishment (a taxable business place created by people) still need local answers. Sources do not resolve them.
- US visits change facts. Work during travel needs advice.

## Mistakes to check

- Copying a US contractor contract to another country.
- Contractor using the company calendar like an employee.
- No local employer registration.
- IP owned by the worker under local law.
- Three years of ignored payroll tax and a $50,000 New York workers' compensation threat are reported YC examples, not typical figures.

## International founders

Remote foreign workers may not need US work permission while abroad (sources). Founder visa work, stock and salary are separate matters. Record exchange rates for payments and watch related-party items: `preparing-form-5472-records`.

## Output

1. Factor table with evidence and contrary facts.
2. Concern level and candidate route, undecided.
3. Document checklist: item, owner, before-work or after.
4. Questions for local employment counsel, tax adviser, US CPA.
5. "Not a classification and not reviewed by a lawyer."

## Stop and refer

Existing dispute, termination, government notice, workers under 18, immigration doubt, leased staff, restrictive covenant, or past misclassification. Never draft backdated contracts.

## Sources

[Employment, Stripe Atlas with Orrick](https://stripe.com/guides/atlas/employment): factors, forms. [Startup mechanics, Kirsty Nathoo, YC](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics) and [legal and accounting basics](https://www.ycombinator.com/library/db-how-to-start-a-startup-legal-and-accounting-basics-for-startups): payroll cases. [Craig Jacoby, Cooley, 2024](https://www.techstars.com/blog/founder-advice/8-legal-to-dos-before-your-first-investment): IP first. [IRS W-8BEN](https://www.irs.gov/instructions/iw8ben): certificate use, checked 2026-11-30.
