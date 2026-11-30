# Calculation: pass rates and regressions

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

One row per result: version, split, step, case, passed. Trim spaces. Passed values, capitals ignored: 1, true, yes, pass; or 0, false, no, fail.

Stop and ask if there are no results, any field is blank, passed is another word, or the same version + split + step + case appears twice. Over about 30 rows use a spreadsheet.

## Steps

1. Group by version + split + step. Pass rate = passed / results in the group. Show passed/results = rate, 1 decimal, sorted by version, split, step. Do not merge splits: the holdout stays separate.
2. To compare, name one old and one new version; both must exist.
3. Match results on split + step + case.
4. Regressed = passed in old, failed in new. Fixed = failed in old, passed in new. List each by split, step, case.
5. Shared = keys present in both. One side only = keys present in exactly one of the two. Regressed and fixed come from shared keys only.

## Spreadsheet

Columns A-E as above, row 2 on; old version in K1, new in K2. COUNTIFS ignores capitals, so use one spelling per name.
- Pass as number, F2: `=IF(ISNUMBER(MATCH(LOWER(TRIM(E2)),{"1","true","yes","pass"},0)),1,IF(ISNUMBER(MATCH(LOWER(TRIM(E2)),{"0","false","no","fail"},0)),0,"ERROR"))`
- Duplicate, G2: `=IF(COUNTIFS(A:A,A2,B:B,B2,C:C,C2,D:D,D2)>1,"DUPLICATE","")`
- Group passes: `=COUNTIFS(A:A,"v1",B:B,"hold",C:C,"e2e",F:F,1)`; group size: the same without the last pair.
- Comparison, H2, for rows of either version:
  `=IF(A2=$K$1,IF(COUNTIFS(A:A,$K$2,B:B,B2,C:C,C2,D:D,D2)=0,"one side",IF(AND(F2=1,SUMIFS(F:F,A:A,$K$2,B:B,B2,C:C,C2,D:D,D2)=0),"REGRESSED",IF(AND(F2=0,SUMIFS(F:F,A:A,$K$2,B:B,B2,C:C,C2,D:D,D2)=1),"fixed","same"))),IF(AND(A2=$K$2,COUNTIFS(A:A,$K$1,B:B,B2,C:C,C2,D:D,D2)=0),"one side",""))`
- Count with `=COUNTIF(H:H,"REGRESSED")` and so on. Shared = REGRESSED + fixed + same. Clear any ERROR or DUPLICATE first.

## Worked example 1 (split hold, step e2e)

| Case | v1 | v2 |
|---|---|---|
| 1 | 1 | no |
| 2 | 0 | pass |
| 3 | - | true |

- v1: 1/2 = **50.0%**. v2: 2/3 = **66.7%**.
- Regressed: case 1. Fixed: case 2. Shared: 2. One side only: 1 (case 3).
- The rate rose although a case broke: always list regressions.

## Worked example 2

v1 case 1 passes, v2 case 1 fails: 1/1 = 100.0%, 0/1 = 0.0%; regressed case 1; shared 1; one side 0.

## Self-check

- Passed + failed = results, per group. Group sizes add to all rows.
- Results in old + results in new = 2 x shared + one side only (2 + 3 = 2 x 2 + 1).
- On shared keys: new passes = old passes + fixed - regressed (1 = 1 + 1 - 1).
