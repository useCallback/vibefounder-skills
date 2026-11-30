# Survey scores with privacy: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- One row per response: segment, recommend (whole number 0 to 10), here in 12 months (yes, no, unsure). Nothing else: no names, no comments.
- Minimum group: whole number, at least 5 (default 5). Never lower it.
- Missing or out-of-range value: stop and ask; do not turn a blank into unsure.
- Fewer responses in total than the minimum: report no scores.
- Over about 30 responses, use the spreadsheet. Keep the raw sheet private.

## Scores for any group of n

- Promoters = 9 or 10. Detractors = 0 to 6. 7 and 8 count only in n.
- eNPS = 100 x (promoters - detractors) / n, 1 decimal (-100 to 100).
- Plan to stay % = 100 x yes / n; unsure % = 100 x unsure / n; 1 decimal. No is the rest.

## Hiding, before showing any segment

1. Hide every segment with fewer responses than the minimum.
2. If nothing is hidden, or everything is hidden, stop.
3. If **exactly one** segment is hidden, or the hidden segments together have fewer responses than the minimum, also hide the smallest segment still shown (tie: first by name).
4. Repeat step 3 until neither holds or all are hidden (at most as many rounds as segments).
5. Report: company scores, shown segments A to Z, names of hidden segments. Give no counts or scores for hidden segments.
Why: a single hidden group could be found by subtracting the others from the total. Use the same segments each time; different cuts or dates can also reveal people.

## Spreadsheet

A segment, B recommend, C stay (`yes`, `no`, `unsure`); segment name in E2.
- n `=COUNTIF(A:A,E2)`. eNPS `=ROUND(100*(COUNTIFS(A:A,E2,B:B,">=9")-COUNTIFS(A:A,E2,B:B,"<=6"))/F2,1)` with n in F2.
- Stay `=ROUND(100*COUNTIFS(A:A,E2,C:C,"yes")/F2,1)`; unsure likewise. Then apply the hiding steps to F by hand.

## Worked example

Segment a: five 9s (yes), five 6s (unsure). Segment b: ten 8s (no). n = 20.
- Company: (5 - 5) / 20 = 0.0; stay 5/20 = 25.0%; unsure 25.0%.
- a: 0.0, stay 50.0%, unsure 50.0%. b: 0.0, stay 0.0%, unsure 0.0%. None hidden.
Hiding: a 10, b 7, c 2, all 9s and yes.
- c is below 5: hidden. Exactly one hidden: hide the smallest shown, b (7). Two hidden, 9 responses together: stop.
- Report the company (19 responses, eNPS 100.0, stay 100.0%), segment a (10), hidden: b and c.

## Self-check

Promoters + detractors + middle = n. Yes + no + unsure = n. Segment counts add to the company count. Never one hidden segment alone, unless it is the only segment. Check predictions on your own later exits.
