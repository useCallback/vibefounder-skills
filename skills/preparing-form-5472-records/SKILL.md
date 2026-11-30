---
name: preparing-form-5472-records
description: Builds a related-party ledger, evidence index and CPA packet for IRS Form 5472 when a US company has foreign owners. Use when a founder says "do I need Form 5472", "my foreign-owned LLC had no revenue", "I paid the company's costs myself", "what records for the $25,000 penalty", or "prepare my 5472 for the accountant". Not for completing or filing the return.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
  rules-checked-at: "2026-11-30"
---

# Preparing Form 5472 records

Form 5472 tells the IRS about dealings between a US company and its foreign owners or their other companies. The penalty is $25,000 and also covers bad records and a substantially incomplete form. Founders fail because nobody wrote the dealings down.

## Light path

If asked only "do we need it?", use the trigger table, name the unknowns, and say a CPA decides.

## Ask

Entity (C corp, or LLC owned 100% by one foreign person); tax year; each owner's percentage by votes and by value at any time in the year, including ownership through companies or relatives; each owner's US tax status; every company owned by an owner or close relative; dealings in the year. Names and percentages only. **No SSN, ITIN, passport, foreign tax ID or bank numbers**: the preparer collects those.

## Trigger table

| Question | C corp | US LLC wholly owned by a foreign person ("disregarded entity", DE) |
|---|---|---|
| Who | At least one foreign person holds 25% of votes **or** value, directly or indirectly, at any time in the year | The foreign owner itself |
| What | A reportable transaction with a related party, foreign or domestic | Same, **plus** formation, contributions, distributions, closing |
| Return | Attached to Form 1120 | Pro forma Form 1120 with Form 5472 attached: name, address, items B and E only |
| Filing | With the return, by its due date including extensions | No e-filing. Fax 855-887-7737 or the dedicated Ogden address; write "Foreign-owned U.S. DE" on top |
| Extension | Form 7004 | Form 7004 by the original due date, to the same dedicated fax or address, with the Form 1120 code |

- Related party includes the 25% owner and persons related to that owner or to the company. A founder's company at home often qualifies.
- Two 50% owners can both be 25% holders. Four equal owners each hold 25%.
- Attribution (counting relatives' and companies' shares) is not a chat calculation. List the links; the CPA applies section 318.
- A foreign company doing business in the US can also be a reporting corporation. Stop and refer.
- Zero revenue does not settle it. Transactions do.
- Several exceptions exist; most do not apply to a DE. Ask the CPA to name the one relied on.

## Procedure

1. Draw the ownership list, then the related-party list. Founder confirms both.
2. Walk the year month by month from bank statements, cards, invoices and email. Ask the hunt list below for each related party.
3. Enter each item with date, party, direction, currency, exchange rate, evidence file. Use one documented rate source. Keep a copy of the rate.
4. Total the ledger with `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
5. Clear or explain every flag. Never net a payment against a receipt.
6. For anything without money, write what was given, by whom, and a value estimate with its basis.
7. Build the packet and check that the party list, ledger and evidence index agree.

**Hunt list:** founder paid a company bill; reimbursement; loan either way and its interest; software, code or trademark moved between companies; work by a home-country team; rent or equipment shared; services with no invoice; free use of anything; salary or fees; royalties; money put in or taken out; costs before formation.

## Rules the packet must respect

- A separate form for each related party with a reportable transaction. The calculation counts names; the CPA confirms.
- Dollar amounts with a schedule of exchange rates.
- A reasonable estimate must fall within 75% to 125% of the true amount. Use only when the true figure cannot be determined.
- An actual total of $50,000 or less for a transaction or series with a foreign related party may be shown as "$50,000 or less". The calculation marks candidates per category; it does not decide what a "series" is.
- Loans: opening and closing balance, or monthly average. Balances that existed on the first day count.
- Accrual books report accrued amounts too.
- No US number for the foreign person: the company may assign its own reference ID, letters and digits only, up to 50, kept the same every year and never reused. No IRS application. A DE must also give foreign tax numbers if they exist.
- US related parties can trigger filing, but their items are not itemized in Parts IV to VI. The calculation lists them separately.
- DE formation and capital movements go in Part V with a description. The calculation warns if a C corp uses that kind; ask the CPA how share purchase money is treated.

## Mistakes to check

- "Nothing happened" without a bank and card review.
- Applying the LLC contribution rule to a C corp, or the reverse.
- Mixing personal payments; see `setting-up-startup-books`.
- Deleting old reference IDs.
- Waiting for an IRS notice: if failure continues over 90 days after notice, another $25,000 applies per related party for each 30-day period or part.

## Output

1. Trigger table filled with YES, NO, UNKNOWN and evidence.
2. Ownership and related-party map.
3. Ledger totals plus unresolved flags.
4. Evidence index and exchange-rate schedule.
5. Non-money schedule: property, rights, services, value basis.
6. Questions for a US CPA; questions for a home-country adviser.
7. "Records prepared for an adviser. Not a return. Not reviewed by a lawyer or CPA."

## Stop and refer

Missed year, IRS notice, partnership, cost-sharing deal, intercompany licence or pricing policy, foreign company with US activity, criminal or fraud concern.

## Sources

[IRS Instructions for Form 5472 (Rev. 12/2024)](https://www.irs.gov/instructions/i5472): all rules above, checked 2026-11-30. [IRS Instructions for Form 1120](https://www.irs.gov/instructions/i1120): DE pro forma return, checked 2026-11-30. Dates: `planning-us-compliance`.
