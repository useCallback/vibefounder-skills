---
name: preparing-w8-form
description: Chooses between W-8BEN, W-8BEN-E, W-9 and other certificates and prepares a line worksheet plus expiry dates for a non-US person or company paid by a US payer. Use when a founder says "a US client wants a W-8", "W-8BEN or W-8BEN-E", "Stripe or my bank asks for a tax form", "what is chapter 4 status", "can I claim a treaty rate", or "when does my W-8 expire". Not for deciding treaty eligibility or signing.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
  rules-checked-at: "2026-11-30"
---

# Preparing a W-8 form

A W-8 tells a US payer ("withholding agent") that the receiver is not a US person. The wrong form, or no form, can mean 30% is held back. It goes to the payer, **not to the IRS**.

## Light path

One question such as "which form?": ask who owns the income, where the entity was formed, and whether work is done in the US. Answer from the table.

## Ask

Who contracts and receives the money; person or entity; where formed; number of owners; US citizenship, green card or long US stay of any owner (yes or no); what the payment is for; where the work is done; who asked and why; any treaty claim; whether the account is at a US office of a bank. Never ask for tax ID, passport, birth date or account numbers: the founder types those on the form.

## Which form

| Receiver | Form |
|---|---|
| Non-US individual, own income | W-8BEN |
| Non-US company that owns the income | W-8BEN-E |
| US citizen or resident alien, even living abroad | W-9 |
| Delaware or other US corporation, even with only foreign owners | W-9 |
| Single-owner entity ignored for US tax | Not the entity: its owner gives W-8BEN, W-8BEN-E or W-9. Exceptions: treaty claim as a hybrid entity, some bank accounts |
| Non-US partnership | Usually W-8IMY |
| Acting as agent or nominee | W-8IMY |
| Income connected with a US business | W-8ECI, unless it comes through a partnership |
| Nonresident individual claiming exemption on pay for services **performed in the US** | Form 8233 or W-4 |
| Government, tax-exempt body and similar claiming special rules | W-8EXP |

A US multi-owner LLC is normally a US payee (W-9); confirm with a CPA. The instructions treat a payment to a US partnership as a payment to a US person.

## Procedure

1. Choose the form with the table; write the deciding fact.
2. List every unresolved status as a question. If US-connected income is possible, stop and refer before drafting.
3. Fill the worksheet with non-sensitive entries.
4. Decide whether a treaty claim is being made. If not, leave that part empty.
5. Founder checks the facts, adds private data, signs and dates. A typed name alone is not an electronic signature; the payer sets the e-sign method.
6. Give it to the requester **before** payment. Generally one per payer.
7. Work out the dates with `references/calculation.md`. Add the notice date when facts change. Record the result.
   Optional: tested calculators exist in this project's separate `calculators/` folder; use one only if the founder installed it and asks.

## W-8BEN lines (individuals)

| Line | Enter |
|---|---|
| 1 | Person's name. Single owner of an ignored entity: own name; mention the entity on 7 if the account is in its name |
| 2 | Citizenship. Dual: where citizen **and** resident now. A US citizen does not use this form |
| 3 | Home address for tax residence. No P.O. box, bank or mail-only address. Descriptive address allowed where streets are not used |
| 4 | Mailing address only if different |
| 5 | SSN or ITIN, if held |
| 6a / 6b | Foreign tax number; or 6b if an account holder is not legally required to have one |
| 7 | Reference, optional |
| 8 | Birth date MM-DD-YYYY when documenting an account at a US office |
| 9-10 | Treaty claim only |

A US tax number is required to submit the form to a partnership doing business in the US. A treaty claim generally needs a US number **or** a foreign tax number, with exceptions for traded securities.

## W-8BEN-E lines (companies)

| Line | Enter |
|---|---|
| 1-2 | Legal name; country of incorporation. Ignored entity: the owner's name on 1 |
| 4 | Type under **US** tax rules, not home law |
| 5 | Chapter 4 status, needed only if receiving a "withholdable payment" or documenting an account at a foreign financial institution that asked |
| 6-7 | Tax-residence address; different mailing address |
| 8, 9b, 9c | US EIN if required; foreign tax number; or not legally required |
| 14-15 | Treaty claim only |
| Parts IV-XXVIII | Complete **one** matching line 5, if required |
| XXIX | Owner list only for a passive company with substantial US owners (over 10%) |
| XXX | Signature and the capacity box |

Chapter 4 (called FATCA) sorts companies so banks can find US owners. Operating startups usually discuss these with an adviser:
- **Active NFFE** (non-financial foreign entity): must meet the asset and passive income tests printed in Part XXV. Interest, rent and royalties count as passive.
- **Excepted nonfinancial start-up** (Part XIX): must meet its printed conditions and give the formation or board-resolution date.
- **Passive NFFE** (Part XXVI): say no substantial US owners, or list them. An entity that may be active can still choose this disclosure.
Do not pick a status for the founder; show the printed conditions and evidence.

## Treaty rules

- Only a resident under the treaty. Verify the treaty text and the IRS table; do not state a rate from memory.
- A company must also derive the income and pass a limitation-on-benefits test (rules against treaty shopping) if the treaty has one. Tick a box only if that treaty contains it; if the treaty has none, tick "No LOB article".
- Business profits without a permanent establishment need line 10 (W-8BEN) or line 15 (W-8BEN-E) with the treaty article.
- A company treated as a US domestic corporation gets no treaty reduction on US income.

## Validity

Generally from signature until 31 December of the third following year. A change that makes it wrong needs notice within 30 days and a new form. Examples: move to the US; becoming a US resident or citizen; for a treaty claim, leaving the treaty country. Some forms last longer; do not assume.

## Mistakes to check

- Delaware company giving W-8BEN-E.
- Using "chapter 4 status" to guess treaty status.
- Sending the form to the IRS.
- Contractor forms for overseas workers: see `classifying-workers`.

## Output

Form choice and reason; line table with "founder fills privately"; unknowns; dates from the calculation; reminder 90 days before expiry (house rule); adviser questions; "Draft, not signed, not reviewed by a lawyer or CPA."

## Stop and refer

Treaty eligibility, hybrid entity, partnership, financial business, US-performed work, long US stays, joint US owner, or money already withheld.

## Sources

[IRS W-8BEN instructions (Rev. 10/2021)](https://www.irs.gov/instructions/iw8ben) and [IRS W-8BEN-E instructions (Rev. 10/2021)](https://www.irs.gov/instructions/iw8bene): form choice, lines, validity, treaty and status rules, checked 2026-11-30.
