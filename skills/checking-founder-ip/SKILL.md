---
name: checking-founder-ip
description: Builds an agreement log and code provenance list showing whether an employer, university, client or earlier company may have a claim on a startup's work. Use when a founder says "could my employer own our code", "I built this at university", "what should founders sign", "I still have a day job", or "pre-diligence IP check". Not for legal opinions on ownership.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
---

# Checking founder IP

Ownership doubts often appear during a sale or financing, when the other side has the power. IP here means code, designs, inventions, data and names. Find doubts now, while rewriting or a release is still cheap.

## Light path

Ask: did anyone write code while employed, studying or contracted, or using someone else's equipment, money or data? If all answers are no, record them and move to the signing list.

## Ask

For each founder and early contributor: every employer, school, grant, client and earlier company since the first line of work; what they signed; start and end dates; where and on what equipment; funding source; what they made and when; open-source or AI-generated parts; country. File names and dates are enough. Do not ask for confidential employer documents to be shared beyond the founder's own lawyer.

## Procedure

1. **Agreement log.** Person, other party, document, dates, what it says about inventions, outside work, confidentiality and non-competition, in the founder's words plus the clause number.
2. **Timeline.** Place each piece of work on it from commit dates, emails, drafts and design files. Do not edit history.
3. **Overlap test.** Mark each piece: clear, overlap, unknown.
4. **For every overlap**, list the options below without choosing.
5. **Signing list.** Who must assign past and future work to the company.
6. **Counsel brief.**

## Decision rules

| Finding | Branch |
|---|---|
| No overlap, signed assignments | Pass. Keep evidence |
| Written while employed or on a grant | Paul Graham's advice: rewrite it after leaving, or get a written release. Ask counsel before contacting the employer: asking can itself create a dispute |
| Could be rewritten in days | Rewriting by someone not exposed to the old code is often the cleanest question for counsel (house rule) |
| Employer owns data, customer list or trade secrets | Stop use; counsel now. Rewriting does not cure it |
| University or grant funding | Ask for the policy and the grant terms separately |
| Co-founder still employed | Do not write product code together until counsel has read that agreement (house rule) |

- Investors and buyers ask even if the employer never would sue.
- At setup, founders assign their earlier ideas to the company and make it their only job (Graham).
- Skipped paperwork: Graham says a later finance chief fixed ordinary papers, but IP nearly ended the sale. So other paperwork can wait longer than IP.
- If a person delays forming the company, a founder may leave with the work. A signed assignment needs an entity to receive it, so check `choosing-us-structure` for timing.

## Example, dated

Graham's company nearly lost a sale because a student worked on it while funded by another company. The release arrived and the buyer paid more months later. One case, not a forecast. The essays are from 2005 to 2006; verify law.

## Mistakes to check

- Reading only the employment contract and not the handbook or invention schedule.
- Assuming evenings or a personal laptop are always safe.
- Contractors whose paid invoice is treated as ownership.
- Forgetting logo, domain and app store accounts in personal names.
- Deleting emails or rewriting commit dates. Never do this.

## International founders

Employee-invention law, moral rights and university rules differ greatly. Log the country of work for each piece and ask a lawyer **there**, not only in the US. Graham mentions stricter founding paperwork in Germany (2005).

## Output

1. Agreement log.
2. Provenance matrix: component, author, dates, employer at that time, equipment, funding, status, evidence.
3. Missing assignments list.
4. Options per overlap with cost and time, undecided.
5. Counsel questions by country.
6. "Organized facts, not an ownership opinion. Not reviewed by a lawyer."

Then use `auditing-corporate-records` for the full file.

## Stop and refer

Any demand letter, confidential material in the code, restrictive covenant, government grant, or a deal in progress. Draft nothing to the employer without counsel.

## Sources

[How to Start a Startup, Paul Graham](https://paulgraham.com/start.html): assignment, rewriting, sale story. [A student's guide to startups, Paul Graham](https://www.ycombinator.com/library/93-a-student-s-guide-to-startups): student and employer situations.
