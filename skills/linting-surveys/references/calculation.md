# Calculation: survey checklist

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

A flag is a prompt to look, not proof of a fault. English wording; capitals never matter; whole words only unless stated. Convert curly apostrophes to straight ones first. Over about 30 questions, check in batches of ten.

## Inputs

Questions in order: text, type (single, multi, scale or open; not given = single), and options. Stop and ask if there are no questions, a text is empty, or the type is another word.

## Checks per question (each flag at most once, except overlap)

1. **double** - the question text contains *and*, *or*, or a slash. Options are not checked.
2. **vague** - text or any option contains *often, regularly, frequently, sometimes, usually, rarely, occasionally*. Use counts or a time period.
3. **leading** - text contains *don't you, do you agree, wouldn't you, how much do you love, how much do you like, obviously, surely, great, amazing, excellent*.
4. **agree** - text or any option contains *agree, disagree, strongly agree, strongly disagree* ("agreement" does not count). Use an item-specific scale.
5. Open questions: note the number and skip checks 6-8.
6. **options** - single or multi with fewer than two options.
7. **no-exit** - single or multi with two or more options, none of which contains *unsure, not sure, don't know, other, none, prefer not, not applicable, n/a* (here also inside a longer word, so "another" counts; read such cases).
8. **overlap** - single, multi or scale. Take options that begin with a whole number, then "-", "to" or an en dash, then a whole number ("1-5", "10 to 20 people"; not "10+", "$1-5" or "1-5k"). For every pair a-b and c-d: flag if larger of (a, c) <= smaller of (b, d). One flag per overlapping pair.

Scale questions get checks 1-4 and 8, but not 6 or 7.

## Checks on the whole survey

9. **open-count** - more than one open question: keep one.
10. **open-order** - the FIRST open question is not the last question of the survey: put the open question last. With two open questions you get both flags, even if one is last.

Report: question number, code, message; then the total number of flags. Mark false alarms by hand.

## Worked example 1

Q1 "Why?" (open). Q2 "How often is setup fast and easy?" (single; options 1-5, 5-10). Q3 "Setup is easy" (scale; options Strongly agree, Disagree).

| Question | Flag | Because |
|---|---|---|
| Q2 | double | "and" |
| Q2 | vague | "often" |
| Q2 | no-exit | neither option is an exit |
| Q2 | overlap | larger of (1, 5) = 5; smaller of (5, 10) = 5; 5 <= 5 |
| Q3 | agree | both options; one flag |
| Q1 | open-order | question 1 of 3, not last |

Total: **6 flags**. Only one open question, so no open-count.

## Worked example 2

Q1 "How many reports did you make last week?" (single; 0, 1-2, 3-9, Unsure). Q2 "What else should we know?" (open). Ranges 1-2 and 3-9: 3 <= 2 is false, no overlap. "Unsure" is an exit. The open question is last. Total: **0 flags**.

## Self-check

- Read the survey a second time from the last question to the first, one check at a time.
- List the checks that found nothing, to show that they were done.
- Sort numeric ranges by their start: each must begin after the previous one ends.
- Count the flags in the table; the count must equal the reported total.
- A clean result does not prove that the survey is good: the checklist misses meaning.
