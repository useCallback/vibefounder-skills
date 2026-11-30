---
name: choosing-us-structure
description: Helps a founder outside the US, or a non-US citizen, decide whether to form a US company at all and compares staying local, a US LLC, a Delaware C corp, or a flip to a Delaware parent. Use for questions such as "do I need a US company", "LLC or C corp", "should I flip to Delaware", "how do YC companies incorporate", "can I incorporate without visiting the US", "Delaware or Estonia or the UK", or "is it too early to incorporate". Not for filing or tax advice.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
  rules-checked-at: "2026-11-30"
---

# Choosing a US structure

Produce a decision memo and a question list for counsel. Do not choose a tax position. Say once that no lawyer or CPA has reviewed this.

Founders lose money in two ways here: forming too early, and forming the wrong thing and repairing it later.

## Light path

For one narrow question, answer it with the one fact it depends on, then offer the full memo.

## Clear these confusions first

Explain only the ones relevant to this founder:

- **Delaware vs. IRS.** Delaware creates the company. The IRS taxes it. Different calendars.
- **Where formed vs. where operated.** Delaware formation does not cover registration or tax where people work.
- **Company vs. visa.** Owning a US company does not itself give a right to live or work in the US.
- **Company vs. personal tax.** The founder's home country may tax the founder, the company, or both.
- **EIN, SSN, ITIN.** Company number, US individual number, individual tax number.

## Ask

Never assume an unknown. Ask in one message: tax residency and citizenship or green card of each founder; where each person works; any existing company, its assets, IP and contracts; where customers are; funding plan (none, local, US venture, accelerator); co-founders and ownership.

## Decide

| Situation | Usual starting point | Why |
|---|---|---|
| No US funding plan, customers and team local, local payments work | Stay local | A US entity adds filings and cost without a matching benefit |
| Small business, few owners, profits taken out, no venture plan | Compare an LLC with staying local, through a cross-border tax adviser | An LLC's treatment in the home country can be unfavourable. A single-owner foreign LLC has its own filing duty |
| Raising US venture money or joining a US accelerator | Delaware C corp | The standard form US investors expect; YC staff advise it wherever founders live |
| Existing foreign company plus US venture plan | Flip to a Delaware parent, only with counsel in both countries | Share exchange can trigger home-country tax; IP and contracts must be traced |
| Still testing ideas, part-time, team uncertain | Wait | Forming early starts obligations; reassess at first revenue, valuable shared IP, liability, or funding |

Venture funding is one path. If the founder has no venture plan, say plainly that the accelerator-style default may not fit.

An accelerator's accepted countries change. YC's list was reported to change twice around early 2026. Ask the founder to open https://www.ycombinator.com/deal and paste the current list.

**When (YC; Cooley's Jacoby).** Wait while the idea, team or commitment is uncertain. Act when more than one person creates valuable IP, when about to charge customers, or when liability appears. Paperwork can wait more than IP: see `checking-founder-ip`.

**Which country.** YC's CFO says Delaware wherever founders live, with exceptions; Legal Nodes (sells legal services, 2022) says match market, investors and team. Separator: the target capital source. US venture: Delaware. Otherwise score the places with `references/countries.md`.

**Mission.** If a binding purpose matters, read `designing-mission-governance` before taking investors.

## If Delaware C corp: the usual order

1. Form the corporation; appoint a registered agent.
2. Adopt bylaws; appoint directors and officers.
3. Assign all earlier IP to the company.
4. Founders **buy** stock under signed agreements and actually pay. Talking about a split does not issue shares.
5. Four-year vesting with a one-year cliff is the common founder term.
6. Decide on an 83(b) election with an adviser **before** stock is issued. The limit is 30 days after transfer and cannot be repaired. See `preparing-83b-election`.
7. Get an EIN. Without a US residence or office, the IRS online route is closed; phone, fax or mail remain. See `preparing-ein-application`.
8. Open the company account. Keep personal money separate.
9. Register where people actually work; a Delaware company doing business in California needs California registration (YC).
10. Store every signed document in one place, with one named owner. Founder emails are not board approval.

For each step record owner, date and proof. Filing alone is not a finished company: one found its later share actions invalid because the first stock was never papered.

Service or lawyer? Standard facts: online service. Unusual facts (existing company, odd ownership, earlier employer claims): lawyer. Prices in the 2017 YC talk are dated.

## A repair to avoid

A bad conversion from an out-of-state LLC cost one YC company six months, four law firms and about $500,000. Use lawyers who do startup work, and prefer standard documents.

Residence is not required to incorporate, and founders need not be physically present. Banking, payment and sanctions rules are separate: verify the founder's country with the provider before forming.

## Output

1. **Recommendation:** one option and the fact that would change it.
2. **Comparison:** the two closest options only, with cost, filings, funding fit, unknowns.
3. **Facts missing.**
4. **Questions for US counsel** and, separately, **for home-country counsel**.
5. **Next step this week.**

## Stop and refer

Existing company with assets or employees; missed deadline; IRS letter; founder living in or working from the US; more than one tax residence; sanctioned country; a tax-treaty question.

## Sources

[YC: Startup mechanics](https://www.ycombinator.com/library/JR-how-to-start-a-startup-startup-mechanics) · [YC: Legal and accounting basics](https://www.ycombinator.com/library/db-how-to-start-a-startup-legal-and-accounting-basics-for-startups) (older talks; costs and providers have changed) · [IRS SS-4](https://www.irs.gov/instructions/iss4) · [IRS 5472](https://www.irs.gov/instructions/i5472) · [Craig Jacoby, Cooley, 2024](https://www.techstars.com/blog/founder-advice/8-legal-to-dos-before-your-first-investment) (triggers) · [Equity, Stripe Atlas with Orrick](https://stripe.com/guides/atlas/equity) · [Daria Zhuk, Legal Nodes, 2022](https://www.techstars.com/blog/founder-advice/how-to-choose-the-best-country-for-registering-your-startup) (countries) · [YC country change coverage](https://thelogic.co/news/y-combinator-resume-canada/)
