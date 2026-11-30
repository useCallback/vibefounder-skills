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

An EIN (Employer Identification Number) is the company's US tax number. Founders abroad lose weeks by using the closed online route, writing the wrong entity wording, or applying twice. This produces a worksheet; the founder applies.

## Light path

If asked only "which route?", use the route table and stop. If asked only about one line, answer that line and link the IRS page.

## Ask

Exact legal name on the charter (with Inc., LLC); state and date of formation; entity type and number of LLC owners; where the company has a legal residence, main place of business, or main office or agency; who controls the company's money and assets; whether that person has, or can get, an SSN or ITIN (**yes or no, never the number**); start date of US business; accounting year end; expected US employees in 12 months; first US wage date; whether the company already has an EIN or has applied.

## Choose one route

| Situation | Route open per IRS | Timing stated by IRS |
|---|---|---|
| No legal residence, main place of business, or main office or agency in the US or its territories | Phone 267-941-1099 (not toll-free), Mon-Fri 6:00 to 23:00 Eastern; fax 304-707-9471 from outside the US, 855-215-1627 from inside; mail | Phone: during the call. Fax: about 4 business days. Mail: about 4 weeks |
| Has one in a US state or DC | Online if the responsible party has a valid SSN, EIN or ITIN; otherwise fax 855-641-6935 or mail | Online: immediate |

- A US registered agent is not automatically a "principal office or agency". The instructions do not say it is. If that is the only US link, ask a tax adviser before using the US-resident route.
- Use **one** method. A second route can create a second EIN.
- One EIN per responsible party per day.
- Fax numbers can change; reopen the IRS page on the day. Mail 4 to 5 weeks before the EIN is needed.
- Phone: the caller must be authorized to receive the EIN and answer questions. The IRS may ask for the signed form within 24 hours.

## Procedure

1. Confirm no EIN exists and no application is pending.
2. Pick the route and record the reason.
3. Fill the worksheet below with facts from company documents. Write `UNKNOWN` for gaps.
4. Check name spelling letter by letter against the charter.
5. Ask the founder to confirm the responsible party (line 7a) and the entity box (line 9a).
6. Founder adds private numbers directly on the form, signs, and applies.
7. Save: signed copy, date, time, agent or fax confirmation, and later the EIN notice.
8. Put a 60-day reminder on any later change of responsible party (Form 8822-B).

## Lines that go wrong

| Line | Rule | Check |
|---|---|---|
| 1 | Name exactly as on the charter, with suffix | Not the brand; a trade name goes on 2 |
| 4a-4b | Mailing address; country in full | 5a-5b only if the physical address differs; no P.O. box there |
| 6 | Primary physical location | |
| 7a | Responsible party is a **natural person** who owns, controls or directs the entity and its funds | Not a formation agent, holding company or registered agent |
| 7b | SSN or ITIN. If the person has none **and cannot get one**, write `foreign` or `N/A`. Do not leave blank | Founder must confirm "ineligible", not just "not yet applied" |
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

**LLC wording on 9a and 10**
- Two or more owners, default treatment: Partnership.
- Foreign-owned single-member LLC that needs the EIN for Form 5472: tick Other on 9a and write `Foreign-owned U.S. disregarded entity-Form 5472`; on 10 tick Other and write `Foreign-owned U.S. disregarded entity filing Form 5472`.
- LLC choosing corporate tax treatment: stop; that is an election for an adviser. SS-4 itself makes no election.

**Designee section:** only if someone else should receive the EIN and answer questions; needs the applicant's signature. If that person's address or phone matches the company's, fax or mail is required. Authority ends when the EIN is issued.

## Mistakes to check

- Guessing the US route because a service sold a US mailbox.
- Applying again because the first answer is slow. Call 800-829-4933 about a mailed application.
- Putting a personal SSN where an EIN belongs.
- Missing a return because no EIN arrived: the IRS says write "Applied For" and the date on a paper return. E-filing needs the EIN, so ask a preparer.

## Output

1. Route, reason, number or address, and date checked.
2. Table: line, entry, source document, status (ready, UNKNOWN, founder fills privately).
3. Phone call sheet in line order, if phone.
4. Questions for a US CPA.
5. "Draft prepared from founder answers. Not reviewed by a lawyer or CPA. Not submitted."

Never collect passport, SSN, ITIN or bank numbers in chat or files.

## Stop and refer

Existing or duplicate EIN, unclear control, trust or fund ownership, election (Form 8832 or 2553), an IRS letter, or a return already due.

## Sources

[IRS Instructions for Form SS-4 (Rev. 12/2025)](https://www.irs.gov/instructions/iss4): routes, numbers, lines, limits, checked 2026-11-30. [IRS Instructions for Form 1120](https://www.irs.gov/instructions/i1120): foreign corporations are sent to the same phone number; "Applied For" rule, checked 2026-11-30.
