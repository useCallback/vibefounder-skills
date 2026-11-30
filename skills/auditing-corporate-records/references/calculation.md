# Records reconciliation by hand

Single share class. For several classes do each alone and send the result to counsel.

## Inputs
- `authorized` shares; `reserved_pool` (missing means 0).
- Each holder, listed **once**: `issued`, `vested`, `repurchased` (missing means 0), and yes / no / unknown for `repurchase_paid`, `agreement_signed`, `purchase_paid`, `board_approved`. Whole shares, no negatives.
- `cap_table`: name and shares as the cap table shows them.
- Each contributor: name, work, `assignment_signed` yes / no / unknown.
Blank means unknown. "Yes" needs a document you opened; do not accept memory. A holder listed twice is an error: combine or rename first. Over ~30 holders use a spreadsheet.

## Steps for each holder
Outstanding = issued − repurchased. Write an issue when:
1. repurchased > issued → "repurchased more than issued".
2. vested > issued → "vested more than issued".
3. repurchased above 0 and vested > outstanding → "repurchase may include vested shares; check the agreement".
4. repurchased above 0 and repurchase_paid is not yes → "repurchase payment not proven".
5. agreement_signed, purchase_paid, board_approved, each: no → "missing"; unknown → "not proven" (stock agreement signature, share purchase payment, board approval).

## Company steps
6. For every name in the cap table or the records, A to Z: if cap table shares differ from outstanding (absent = 0), write "cap table X but records Y".
7. Used = sum of outstanding + reserved_pool. If used > authorized: "outstanding plus reserved exceeds authorized". Authorized left = authorized − used (may be negative; show it).
8. Each contributor without a yes: no → "IP assignment missing"; unknown → "IP assignment not proven". Add the work, or "work not described".

Do not set severity; counsel does.

## Spreadsheet
Row per holder: outstanding `=C2-D2`; mismatch `=IF(IFERROR(VLOOKUP(A2,cap!A:B,2,FALSE),0)<>E2,"mismatch","")`; then look for cap-table names with no record row.

## Worked example
Authorized 30, reserved 20. Holder A: issued 100, vested 25, repurchased 80, repurchase paid unknown, agreement signed no, purchase paid unknown, board approved yes. Cap table A 100, B 5. Contributor D, logo, assignment unknown.
- A outstanding 100 − 80 = 20. Vested 25 > 20 → repurchase may include vested shares. Repurchase payment not proven. Signature missing. Purchase payment not proven.
- A: cap table 100 but records 20. B: cap table 5 but records 0.
- Used 20 + 20 = 40 > 30 → exceeds authorized. Authorized left −10.
- D: IP assignment not proven (logo).
- 8 issues in total; outstanding total 20.

Clean case: authorized 120, reserved 20, A issued 100, vested 25, all yes, cap table 100, contributor signed: no issues; authorized left 0.

## Self-check
- Sum of issued − sum of repurchased = outstanding total.
- Cap table total − outstanding total = sum of the mismatches (example: 105 − 20 = 80 + 5).
- Outstanding + reserved + authorized left = authorized.
- Every holder and contributor was looked at; count them.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
