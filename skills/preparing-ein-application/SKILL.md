---
name: preparing-ein-application
description: Prepares a line-by-line Form SS-4 worksheet and application route for a founder outside the US who needs an EIN and has no SSN or ITIN. Use when a founder says "how do I get an EIN without an SSN", "the IRS online EIN form rejects me", "what do I write on line 7b", "what number do I call for an EIN", or "fax or mail SS-4". Not for ITIN applications, tax elections, or submitting the form.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
  rules-checked-at: "2026-11-30"
---

# Preparing an EIN application

An EIN (Employer Identification Number) is the company's US tax number. Founders abroad lose weeks by choosing a route they cannot use, writing the wrong entity wording, or applying twice. This produces a worksheet. The founder applies.

## Light path

For a route alone, use **Choose one route** and the stop rules. Give one method and the reason if eligible, then stop. For one line, give its rule and any stop condition with the [IRS instructions](https://www.irs.gov/instructions/iss4). For people, ask only about roles and status. Never request personal names, ID numbers or form copies.

Before answering line 7 or drafting the worksheet, check the revision. In 12/2025, 7a was the responsible party's name and 7b their ID. Switch to the [blank 12/2026 Form SS-4](https://www.irs.gov/pub/irs-pdf/fss4.pdf) and matching instructions. If unsure, ask only for the revision date and field labels. Stop until they match.

On the 12/2026 form, 7b is only for a minor applicant. Check the applicant type on line 1. For a company, leave 7a unchecked and skip 7b even if an owner is a minor. Use 7c for the responsible party's name and follow the 7d rule below for their ID.

## Ask

Exact legal name on the charter (with Inc., LLC), place and date of formation, entity type and number of LLC owners. Where are the company's legal residence, principal place of business and principal office or agency? Which role controls its money and assets? Does that person have an SSN or ITIN? If neither, check for a pending application and ask whether they are ineligible for both.

Start date of US business, accounting year end, expected US employees in 12 months, first US wage date and whether the company already has an EIN or has applied.

## Choose one route

If the company already has an EIN or has applied, stop. An authorized person can call 800-829-4933 to check a mailed application. This is separate from applying by phone.

Refer minor applicants and government entities. For a company, confirm who controls it and check ID status under 7d below. Stop and refer if control is unclear or the 7d entry is unresolved.

Check formation, principal place of business and who would apply. A third-party designee needs signed authorization. If their address or phone matches the company's, use fax or mail only. Ask only whether they match. See the designee section below.

| Method | When to use it | Timing or contact |
|---|---|---|
| Online | Domestic company with **both** formation and principal place of business in the US or its territories. Only the responsible party or an authorized representative can apply, using the responsible party's valid SSN or ITIN. | Immediate if approved |
| Phone | International applicants only, created or organized outside the US and its territories. The caller must be authorized to receive the EIN and answer SS-4 questions. | 267-941-1099 (not toll-free), Mon-Fri 6:00 to 23:00 Eastern |
| Fax or mail | Available regardless of formation. Check the destination below. | Fax generally within 4 business days with a return fax number. Mail about 4 weeks. |

The online page lists phone for businesses based abroad. Follow the narrower SS-4 phone rule. If the company was formed in the US or its territories but its principal place of business is outside both, use fax or mail. If formed abroad but based in the US or a territory, prefer fax or mail. Verify phone eligibility with the IRS if international status is unclear.

The instructions list several IDs for online use, but the tool accepts an EIN only for government entities.

For fax and mail, does the company have **any** legal residence, principal place of business or principal office or agency in the 50 states or DC?

- **Yes.** Fax to 855-641-6935. Mail goes to Internal Revenue Service, Attn: EIN Operation, Cincinnati, OH 45999.
- **No**, including territory-only locations. Check where the fax is sent from. Use 855-215-1627 from within the US or 304-707-9471 from outside the US. Mail goes to Internal Revenue Service, Attn: EIN International Operation, Cincinnati, OH 45999.

Do not assume a registered agent or mailbox is a principal office. Ask an adviser if the location test is unclear. If the fax origin is unclear, including how to treat a territory, verify the number with the IRS or use mail. Recheck destinations that day.

- Use **one** method. A second route can create a second EIN.
- One EIN per responsible party per day.
- Mail at least 4 to 5 weeks before the EIN is needed.
- If requested during a phone application, the founder must mail or fax the signed form with any designee authorization within 24 hours as directed by the IRS.

## Procedure

1. Confirm no EIN exists and no application is pending.
2. Pick the route and record the reason.
3. Fill the worksheet below with facts from company documents. Write `UNKNOWN` for gaps.
4. Check name spelling letter by letter against the charter.
5. Ask the founder to check the responsible party's name privately (line 7c), confirm ID status (line 7d) and check the entity box (line 9a).
6. Founder enters private details directly on the blank IRS form or in the IRS online tool, signs as required and applies.
7. Founder privately saves the signed copy, date, time, agent or fax confirmation and later the EIN notice.
8. Put a 60-day reminder on any later change of responsible party (Form 8822-B).

## Lines that go wrong

| Line | Rule | Check |
|---|---|---|
| 1 | Name exactly as on the charter, with suffix | Not the brand; a trade name goes on 2 |
| 4a-4b | Mailing address; country in full | 5a-5b only if the physical address differs; no P.O. box there |
| 6 | Primary physical location | |
| 7a | Check only if the applicant is a minor, including when someone applies on the minor's behalf | A minor owner does not make a company a minor applicant |
| 7b | Minor applicant's SSN or ITIN only, filled privately | Otherwise skip 7b |
| 7c | Privately enter the full name of the **individual** who ultimately owns or controls the company and can direct its funds | No holding company. Being a registered or formation agent does not establish control |
| 7d | Required. Responsible party's SSN or ITIN, filled privately. Only a government entity applicant may use an EIN here | Use `foreign` or `N/A` only if the founder confirms the person has neither number **and is ineligible for both** |
| 8a-8c | LLC questions | Corporation: No |
| 9a | C corp: Corporation, form 1120 | See LLC wording below |
| 10 | Tick one box only; never N/A | Usually "Started new business" with the type |
| 11 | For foreign applicants, the date US business began or was acquired | |
| 12 | Last month of accounting year | Must match the plan in `planning-us-compliance` |
| 13 | Employees expected, zero allowed | If none, skip 14 |
| 14 | Form 944 choice | Leave to a payroll adviser if employees are expected |
| 15 | First US wage date, or N/A | A separate rule covers payments to nonresident aliens |
| 16-17 | Main activity and detail | Required |
| 18 | Was an EIN issued before? | |

- For a minor applicant, the parent or guardian's full name goes on 7c and their SSN or ITIN on 7d. Keep both private. Stop and refer this case to an adviser.
- No SSN or ITIN yet? If eligible for either, waiting on a pending application or unsure, mark 7d `UNKNOWN` in the worksheet only. Stop and refer. Never assume ineligibility just because the person has not applied. Do not enter `UNKNOWN` or `Applied For` on 7d.

**LLC wording on 9a and 10**
- Two or more owners, default treatment: Partnership.
- Foreign-owned single-member LLC that needs the EIN for Form 5472: tick Other on 9a and write `Foreign-owned U.S. disregarded entity-Form 5472`; on 10 tick Other and write `Foreign-owned U.S. disregarded entity filing Form 5472`.
- LLC choosing corporate tax treatment: stop; that is an election for an adviser. SS-4 itself makes no election.

Use the **designee section** only to authorize someone to receive the EIN and answer questions. It requires the applicant's handwritten signature. Authority ends when the EIN is assigned and released to the designee. Use the taxpayer's mailing address.

## Mistakes to check

- Guessing the US route because a service sold a US mailbox.
- Applying again because the first answer is slow.
- Putting a personal SSN where an EIN belongs.
- Missing a return because no EIN arrived: the IRS says write "Applied For" and the date on a paper return. E-filing needs the EIN, so ask a preparer.

## Output

1. Route, reason, IRS contact or link and date checked.
2. Table: line, entry, source document, status (ready, UNKNOWN, founder fills privately).
3. Phone call sheet in line order, if phone.
4. Questions for a US CPA.
5. "Draft prepared from founder answers. Not reviewed by a lawyer or CPA. Not submitted."

Never collect or repeat personal names or any passport, SSN, ITIN, EIN or bank numbers in chat, notes or files. Use `founder fills privately` for private entries in the worksheet and phone sheet.

## Stop and refer

Existing or duplicate EIN, unclear control, trust or fund ownership, election (Form 8832 or 2553), an IRS letter, or a return already due.

## Sources

Checked 2026-12-19 for lines 7a-7d and route choices only. [IRS Instructions for Form SS-4 (Rev. 12/2026)](https://www.irs.gov/instructions/iss4), [instructions, pages 1-3 and 6](https://www.irs.gov/pub/irs-pdf/iss4.pdf), [online eligibility](https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number) and [blank form, page 1](https://www.irs.gov/pub/irs-pdf/fss4.pdf#page=1). Compare the old 7a-7b on page 3 of the [12/2025 instructions](https://www.irs.gov/pub/irs-prior/iss4--2025.pdf#page=3).

Earlier checks (2026-11-30) used the 12/2025 instructions for other lines and limits. The [IRS Instructions for Form 1120](https://www.irs.gov/instructions/i1120) were also checked then for the `Applied For` rule.
