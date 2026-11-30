---
name: planning-us-compliance
description: Builds a dated first-year compliance calendar for a Delaware C corporation with non-US founders, covering 83(b), Form 1120, Form 5472, Delaware annual report and BOI status. Use when a founder asks what to file in the US, about deadlines, Form 5472, 83(b) for non-residents, BOI reports, or penalties after incorporating. Not for preparing returns.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
  rules-checked-at: "2026-11-30"
---

# Planning US compliance

Give dates, triggers and questions. Do not decide a tax position. State that no lawyer or CPA has reviewed this.

## Ask

Formation date; when each founder's stock was **transferred** and whether it vests; tax year end; largest holding by any one foreign person, direct or indirect; loans, payments, reimbursements, services or property between the company and its owners or their other companies; where people work; revenue; employees and contractors.

If stock transferred within the last 30 days, handle 83(b) **before anything else**.

## Three common errors

**"Every foreign-owned company files Form 5472."** Entity type matters.
- *C corp:* files if one foreign person owns at least 25% (votes or value, with attribution) **and** there was a reportable transaction with a related party. Zero revenue does not settle it either way.
- *Single-member LLC owned by a foreign person:* usually files 5472 with a pro forma 1120, and contributions and distributions can count as transactions.
- Penalty $25,000, and more if failure continues after IRS notice. A substantially incomplete form counts as failure.
- Typical triggers to look for: founder loans, paying a founder's home-country company, services or property provided without full payment.

**"I must file a BOI report."** US-formed companies are exempt under a final rule effective 2026-08-14. Some foreign companies registered in a state may still report. Banks may ask about owners separately.

**"No revenue, so no Form 1120."** A domestic corporation files whether or not it has taxable income. An extension (Form 7004) must be requested by the original date and does not move the payment date. Late filing can cost 5% of unpaid tax per month up to 25%; for returns required in 2026 and over 60 days late the minimum is the smaller of the tax due or $525 (verify for later years).

If total tax for the year is expected to be $500 or more, ask the CPA about instalments on the 15th of months 4, 6, 9 and 12 of the tax year. Payments must be electronic. The calculation does not cover these.

## 83(b)

The limit is 30 days after transfer and cannot be repaired. Investors and acquirers ask for proof of filing. Whether a nonresident with no US tax should file is an adviser question; many file protectively because they may later become US taxpayers. Present it as a decision due now, not an instruction. Form 15620 is the IRS form to check; `preparing-83b-election` builds the worksheet and proof packet.

## Procedure

1. Confirm a Delaware C corp. For an LLC, explain the difference above and use `preparing-form-5472-records`; Delaware's LLC tax is a flat $300 by June 1.
2. Collect the inputs listed in `references/calculation.md`. Use `"unknown"` freely.
3. Work every step in `references/calculation.md`.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.
4. Check each date against the linked official page and for US holidays.
5. Turn every UNKNOWN into a question.
6. Give each row one owner and one proof file. A date without proof stays open.
7. No EIN yet: use `preparing-ein-application`. Form 5472 likely: start the ledger now with `preparing-form-5472-records`, not at year end.

## Output

Table: date, item, status, why, source. Then: **decide this week**; **unknowns**; **not covered** (copy the calculation's list); **ask a US CPA**; **ask a home-country adviser**. Suggest two reminders per date.

Keep US form numbers untranslated. Explain each once in plain words. Never ask for passport, SSN or bank numbers.

## Mistakes to check

- Counting 83(b) from formation instead of stock transfer.
- Trusting that a formation service filed; ask for the receipt (YC's CFO and General Counsel report deals failing over missing proof).
- Treating Delaware formation as registration where people work. Investors have found unregistered staff states in diligence (Stripe Atlas finance guide).
- Unpaid payroll taxes: one YC company ignored them for three years. See `classifying-workers`.

## Stop and refer

Missed date, IRS notice, multiple tax residences, US-resident founder, existing foreign group, treaty position, crypto or token issuance.

Official pages: see `references/sources.md`.
