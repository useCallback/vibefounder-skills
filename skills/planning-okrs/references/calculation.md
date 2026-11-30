# OKR plan check: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- Period start and end (end after start). Objectives, each with key results: text, owner, due date, helpers needed.
- Overload limit: default 3 (house rule). Dates YYYY-MM-DD.
- Optional quiz: the goals in order, and each person's answers in order.
- No objectives, or an unreadable date: stop and ask. Never fill in an owner or date.
- Over about 30 key results, use the spreadsheet below.

## Steps

1. Objective with no key results: problem "no key results".
2. For each key result, in order:
   - no owner, or more than one: problem "needs exactly one owner"; otherwise add 1 to that owner's count;
   - no due date: problem "no date";
   - due before start or after end: problem "date outside the plan period". The start and end days are inside.
   - One key result can have several problems. Key result without text: call it "(no text)".
3. Helpers: list each key result under every helper it needs. The same helper twice in one key result counts once.
4. Overloaded = helpers with a count **at or above** the limit. Show the key results.
5. Key results per owner = the counts. Owners with exact same spelling only; unify names first.
6. Quiz: trim spaces and ignore upper/lower case; nothing else. Map paraphrases to one label by hand first, and say so.
   - Asked = number of people.
   - Same order = answers equal the goals, same length and order.
   - Any order = same items ignoring order. Extra, missing or repeated items fail. Same-order people also count here.

## Spreadsheet

A objective, B key result, C owner, D due; helpers one per row on a second sheet (A key result, B helper, duplicates removed).
- Date check `=IF(D2="","no date",IF(OR(D2<start,D2>end),"outside",""))`. Owner count `=COUNTIF(C:C,"Ana")`. Helper load `=COUNTIF(Sheet2!B:B,"security")`.

## Worked example

Period 2027-01-01 to 2027-03-31, limit 2. Objective A: k1 (Ana, 2027-02-01, needs security); k2 (no owner, 2027-04-01, needs security). Objective B: none.
- k1: no problem. k2: needs exactly one owner; date outside the period. B: no key results. Total 3 problems.
- Security: k1 and k2 = 2, at the limit 2: overloaded. With the default 3 it is not. Ana: 1.
Quiz goals x, y. p: X, y. q: y, x. r: z.
- p matches in order (case ignored). q matches any order. r fails. Asked 3; same order 1; any order 2.

## Self-check

Owner counts + key results with an owner problem = all key results. Sum of helper counts = all distinct key-result/helper pairs. Same order is never above any order, nor any order above asked. Read the list again from the bottom up.
