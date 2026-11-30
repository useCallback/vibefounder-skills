# Related-party ledger by hand

Worksheet totals for a preparer, not a return and not form line values. Never record an SSN, passport or bank number. Source: the IRS Form 5472 instructions (Rev. 12/2024, checked 2026-11-30).

## Inputs
- `entity_type`: c_corp or foreign_owned_us_de. Tax year start and end (end not before start).
- Each ledger row, numbered: date, party, is the party foreign (yes / no / unknown), kind, category, direction (paid or received), amount (positive), currency (missing means USD), USD per unit, evidence file.
- Each loan: party, direction (borrowed or loaned), and either 1 to 12 monthly USD balances, or beginning and ending USD balances.
Missing amount or rate: do not guess; the row is flagged and left out of totals. Over ~30 rows use a spreadsheet.

| Kind | Form part |
|---|---|
| monetary | Part IV |
| nonmonetary | Part VI |
| less_than_full | Part VI |
| de_other (formation, contribution, distribution) | Part V |

## Steps for each row, in order
1. Unknown kind or direction: error, correct it first.
2. Date outside the tax year (both ends count as inside): flag "outside the tax year, not totalled"; go to the next row.
3. Foreign status unknown: flag. Status different from an earlier row of the same party: flag "conflicting foreign/US status". The latest row's status is kept.
4. No evidence: flag "no evidence document".
5. Add the party to the list of parties with activity (even if step 7 leaves the row out).
6. Kind de_other and entity c_corp: flag "Part V is only for a foreign-owned US DE; ask the preparer where this belongs". It is still totalled.
7. Currency USD: rate = 1. Amount or rate missing: flag "missing amount, value or exchange rate, not totalled"; next row.
8. USD = amount × rate. A negative result is an error: use a positive amount with a direction.
9. Add USD to the total for the same **party + form part + category + direction**. Never net paid against received.

## Then
- Round each total to cents only after adding (an exact half cent goes to the even cent: 0.125 → 0.12). Mark "at or below 50,000" if the unrounded total ≤ 50,000.
- Loans: monthly balances → average = sum ÷ number of months given, to cents. Otherwise list beginning and ending balances. Add the party to the list.
- Separate forms to discuss = number of parties with activity. US parties = parties whose status is no.
- Sort lines by party, part, category, direction.

## Spreadsheet
A date, B party, C part, D category, E direction, F amount, G rate, H USD `=IF(OR(F2="",G2=""),"",F2*G2)`. Total `=SUMIFS(H:H,B:B,party,C:C,part,D:D,category,E:E,direction,A:A,">="&start,A:A,"<="&end)`. Loan average `=AVERAGE(range)`.

## Worked example
C corp, tax year 2026. All rows party A (foreign), monetary, services, paid, 2026-03-02 unless noted.
1. EUR 1,000 at 1.10, evidence → 1,100.00. 2. USD 50 → 50.00.
3. EUR 1,000, no rate, no evidence → flags: no evidence; missing rate, not totalled.
4. EUR 1,000 dated 2025-12-31 → flag: outside the tax year.
- Line: A, Part IV, services, paid, 1,100 + 50 = **1,150.00**, at or below 50,000: yes.
- Loan borrowed, balances 0, 6,000, 12,000: 18,000 ÷ 3 = 6,000.00 average over 3 months.
- Parties 1. Flags 3. US parties none.

## Self-check
- Totalled rows + flagged "not totalled" rows = all rows.
- Sum of all lines = sum of the USD column for rows in the year.
- Every flag names a row number and is cleared or explained.
- Party list, ledger and evidence index agree.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
