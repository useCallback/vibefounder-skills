# Scorecard check: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- Competencies, each marked must-have or not. Scores: candidate code, interviewer, competency, score, evidence. Use codes, not names.
- Optional stages: name, entered, passed, days each finished candidate spent.
- Scores are whole numbers 1 to 4: 1 no, 2 below the bar, 3 meets, 4 strong.
- Missing score: leave it out; never fill it in. Over about 30 scores, use the spreadsheet.

## Refuse first

- No competencies; a score outside 1 to 4; an unknown competency; the same candidate, interviewer and competency twice; a stage with entered below 1 or passed outside 0 to entered.
- A competency containing any of these **whole words**, any case: age, gender, sex, race, ethnicity, religion, nationality, accent, marital, family, disability, personality, cultural fit, culture fit, or a word beginning pregnan, likeab, attractive. Name the observable behaviour instead. "Language" and "management" are fine.

## Steps, per candidate

1. Table of scores by competency and interviewer. Do not average across competencies or rank candidates.
2. Not covered: competencies with no score.
3. Must-have below bar: any must-have with **any** score below 3.
4. Interviewers disagree: highest - lowest is 2 or more in one competency.
5. No usable evidence: evidence of fewer than five words (split on spaces); blank = 0. Write interviewer/competency.

## Across all

- Scores with evidence % = 100 x (scores - weak) / scores, 1 decimal; none if no scores.
- Per interviewer: count; mean (2 decimals); spread = square root of the average squared distance from the mean, dividing by the count (2 decimals).
- Stages: pass % = 100 x passed / entered, 1 decimal. Median days: middle value, or mean of the two middle values; none if no days.

## Spreadsheet

A candidate, B interviewer, C competency, D score, E evidence.
- Words `=IF(TRIM(E2)="",0,LEN(TRIM(E2))-LEN(SUBSTITUTE(TRIM(E2)," ",""))+1)`. Duplicate `=COUNTIFS(A:A,A2,B:B,B2,C:C,C2)>1`.
- Disagree `=MAXIFS(D:D,A:A,"C1",C:C,"writing")-MINIFS(D:D,A:A,"C1",C:C,"writing")>=2` (only if scored).
- Mean `=AVERAGEIFS(D:D,B:B,"I1")`. Spread (Google Sheets) `=STDEVP(FILTER(D:D,B:B="I1"))`. Days `=MEDIAN(...)`.

## Worked example

Competencies: debugging (must-have), writing, language design. C1: I1 debugging 2, I2 debugging 4, both "clear note with five words"; I1 writing 3, "good". Onsite 10 entered, 4 passed, days 3, 5, 9.
- Not covered: language design. Must-have below bar: debugging (2). Disagree: 4 - 2 = 2, debugging. No usable evidence: I1/writing (1 word).
- Evidence 100 x (3 - 1) / 3 = 66.7%. I1: 2 scores, mean 2.50, spread 0.50. I2: 1, mean 4, spread 0. Onsite 40.0%, median 5 days.

## Self-check

Interviewer counts add to all scores. Covered + not covered = competencies. Mean is between lowest and highest score. Read every row again for evidence. This is an evidence check only; people decide.
