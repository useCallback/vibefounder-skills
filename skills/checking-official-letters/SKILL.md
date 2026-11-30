---
name: checking-official-letters
description: Checks whether a letter or email about Delaware filings or beneficial ownership (BOI) reports looks official, and whether a company has a BOI duty. Use when a founder says "is this Delaware letter real", "someone wants money for a BOI report", "do I still file BOI", "I got Form 4022", or "my company is foreign but registered in a US state". Not for answering real government notices.
license: Apache-2.0
metadata:
  version: "0.1.0"
  status: experimental
  professional-review: "none"
  rules-checked-at: "2026-11-30"
---

# Checking official letters and BOI duty

New US companies get official-looking demands from private senders. Founders abroad cannot easily tell. The opposite error is also costly: ignoring a real notice.

## Light path

"Do I file BOI?": one question first, where was the company formed? Then use the table.

## Ask

A copy or description of the message with personal numbers hidden: sender, address, date, amount, deadline, links, form numbers, how it arrived. Also: country and state of formation, states of registration, and the registered agent's name. Do not open links or scan codes. Do not ask for owner identity documents.

## BOI duty (FinCEN, US Treasury unit)

| Company | Position on the FinCEN page |
|---|---|
| Formed in the US | Exempt. Final rule announced 11 August 2026, effective 14 August 2026 |
| Formed outside the US and registered to do business in a US state | May be a reporting company unless another exemption applies. Registered on or after 26 March 2025: 30 calendar days after notice that registration is effective. Registered earlier: the date was 25 April 2025 |
| US-person owners of a foreign reporting company | Their details need not be reported |

- A Delaware company with only foreign owners is still **formed in the US**.
- Older guidance further down the same FinCEN page is marked as not fully updated. Use the newest alert.
- Delaware's formation page also says the duty is for entities from other countries.
- Banks may ask about owners under their own rules. That is not a BOI filing.

## Letter test

| Sign | Result |
|---|---|
| FinCEN "Form 4022" or "Form 5102" | Fraud: FinCEN has neither |
| "US Business Regulations Dept." | Fraud: no such agency |
| Asks payment to file BOI | Fraud sign: direct filing has no fee |
| BOI penalty threat first arriving by email or phone | Fraud sign: FinCEN does not start that way |
| Unknown link or QR code | Do not use; find the site yourself |
| Delaware demand not from the State or your registered agent | Suspicious per Delaware |
| Delaware notice through the registered agent around December | Matches the state's normal practice; still verify the amount |

One matching sign of fraud is enough to stop payment. **No** match does not prove it is real.

## Procedure

1. Say: pay nothing and reply to nobody until step 4.
2. Extract sender, demand, date and amount into a table. Mark what is unreadable.
3. Apply the letter test and the BOI table.
4. Find contact details independently: corp.delaware.gov, fincen.gov, irs.gov, or the agent named in the company's own records. Founder checks there.
5. Compare the demand with real duties:
   - Delaware corporation: report and tax by 1 March, $50 report fee; see `calculating-delaware-franchise-tax`.
   - Delaware LLC: no annual report, flat $300 tax by 1 June.
   - Corporation formed elsewhere and registered in Delaware: report by 30 June, $250 fee, $250 penalty if late.
   - Federal dates: `planning-us-compliance`.
6. Classify: **likely deceptive**, **cannot tell**, or **may be a real notice**. Give the evidence.
7. A possible real tax notice with a deadline goes to a CPA the same day.

## Decision rules

- A private company may legally sell a filing service. "Not official" is not the same as "fraud". Say which you can support.
- Never advise ignoring an IRS letter because others are fake.
- House rule: two people check before paying any unexpected filing invoice.
- If money or identity data was already sent: keep everything, contact the bank through its known number, and ask counsel. Delaware gives (302) 739-3073 for questions and (302) 577-8600 or 1-800-220-5424 for the consumer unit. The founder makes the contact.

## Mistakes to check

- Assuming foreign **owners** make the company foreign.
- Paying a certificate seller because a bank "may" need one. Delaware says ask the bank first; a short certificate costs $50, the long one $175 (verify).
- Trusting a logo, barcode or state seal.

## Output

Classification; evidence table; real duty it resembles, if any; where to verify; BOI position with the fact it depends on; what not to send; questions for counsel; "Not reviewed by a lawyer or CPA."

## Stop and refer

Court papers, IRS or state notice with a date, identity theft, foreign entity possibly late on BOI, threat involving police.

## Sources

[FinCEN BOI page](https://www.fincen.gov/boi): exemption, dates, fraud signs. [Delaware annual report and tax](https://corp.delaware.gov/paytaxes/): deceptive letters, contacts, foreign corporations. [Delaware: how to form](https://corp.delaware.gov/howtoform/): December notices, LLC tax, certificates. All checked 2026-11-30.
