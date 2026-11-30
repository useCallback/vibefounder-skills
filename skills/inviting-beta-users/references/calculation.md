# Calculation: invitation scores

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

One row per applicant: id, fit, pain, effort, each scored 0-5 (decimals allowed). Batch size: default 10, at least 1.

Stop and ask if an id appears twice, or a score is blank, not a number or outside 0-5. Nothing is guessed: one bad row stops the whole ranking until it is corrected. Over about 30 applicants use a spreadsheet.

## Steps

1. Score = fit x pain x effort. Range 0 to 125. Any zero makes the score 0.
2. Sort by score, highest first. Ties are listed by id in alphabetical order (as text, so "10" comes before "2").
3. The batch is the first rows up to the batch size. Mark a zero score "read by hand".
4. If more applicants exist than the batch size, and the last person inside has the same score as the first person outside, write: "the cut falls inside a tie; choose between tied people by hand".
5. This is a ranking aid only. Read each answer before inviting.

## Spreadsheet

Id, fit, pain, effort in A-D, row 2 on.
- Valid, E2 `=IF(AND(COUNT(B2:D2)=3,MIN(B2:D2)>=0,MAX(B2:D2)<=5,COUNTIF(A:A,A2)=1),"ok","FIX")`
- Score, F2 `=IF(E2="ok",B2*C2*D2,"FIX")`
- Sort the rows by F from Z to A, then by A from A to Z. Fix every FIX before sorting.

## Worked example 1 (batch 2)

| Id | Fit | Pain | Effort | Score |
|---|---|---|---|---|
| a | 5 | 2 | 3 | 5 x 2 = 10; 10 x 3 = 30 |
| b | 4 | 4 | 4 | 4 x 4 = 16; 16 x 4 = 64 |
| c | 5 | 5 | 0 | 25 x 0 = 0 |
| d | 3 | 5 | 2 | 15 x 2 = 30 |

Order: **b 64, a 30, d 30, c 0**. Batch of 2: b and a. The second (30) equals the third (30), so the cut falls inside a tie: choose between a and d by hand. With a batch of 4, c is shown as "0 (zero: read by hand)" and there is no tie note.

## Worked example 2 (batch 10)

One applicant a with 1, 2, 3: score 6, rank 1. Nobody is outside the batch, so no tie note.

## Self-check

- Multiply in another order (effort x pain x fit): same score.
- Every score is 0-125; score / fit / pain returns effort when neither is 0.
- The number of ranked people equals the number of rows; every id appears once.
- Each score in the list is no higher than the one above it.
- Equal scores can hide different profiles (5 x 2 x 3 and 3 x 5 x 2): read both.
