# Calculation: transcript check

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

The list gives prompts for a human reader, not a grade. English wording only; capitals never matter. Convert curly apostrophes to straight ones first. For over about 30 turns use a spreadsheet, one turn per row.

## Inputs

Transcript with one turn per line as "Speaker: text"; the founder's speaker name; optional product words. A label is up to 40 characters, no colon, followed by a colon and a space. A line without a label continues the turn before it; skip blank lines. Stop and ask if it is empty, the first line has no label, or the founder never speaks.

## Counts

1. Number the turns from 1, all speakers. Words: runs of letters, digits, underscores or apostrophes ("follow-up" is two, "don't" is one).
2. Founder word share = 100 x founder words / all words, whole percent.
3. Past events: count every match below in turns by other speakers.
4. Probes: count every match below in founder turns.
5. First product mention: find the first founder turn with a product word (whole word). Report 100 x words in all turns before it / all words, whole percent. Never named, or no product words: "none".

## Flags on founder turns (list turn numbers)

A question is the text after the last . ? or ! up to its question mark.

- **Double:** more than one question mark in the turn ("??" counts as two).
- **Yes/no:** once per question, so a turn may be listed twice. The question may start with any of the fillers *so, and, but, well, ok, okay* (each followed by a space, no comma), then
  - *is, are, was, were, do, does, did, can, could, would, will, should, have, has, had*, with or without n't (don't, isn't, wouldn't; "can't" and "won't" are not caught), then
  - *you, your, it, this, that, there, they, we, he, she, the*.
  - Not flagged if that question contains a probe.
- **Hypothetical or feature** (once per turn): *would you use / buy / pay / like / want; will you use / buy / pay; if we built / made / had; do you like; which feature(s); what feature(s); would it be useful / helpful*.

Probes: *tell me more; what do you mean; why does / did / is / was that; how so; say more; what happened next / then; can you show me; walk me through*.
Past events: *last time / week / month / year / quarter; yesterday; we or I + tried / paid / bought / hired / spent*.
Match whole words only.

Google Sheets word count, text in B2: `=IF(TRIM(B2)="",0,COUNTA(SPLIT(TRIM(REGEXREPLACE(B2,"[^\w']+"," "))," ")))`. Count matches by reading or with Find.

## Worked example (founder Ana, product Ledgerly)

| Turn | Text | Words |
|---|---|---|
| 1 Ana | How do you close the books today? | 7 |
| 2 Ben | Last month we paid an agency. | 6 |
| 3 Ana | Tell me more. | 3 |
| 4 Ben | It took nine days (next line) of chasing. | 6, without "next line" |
| 5 Ana | Would you use Ledgerly? Do you like it? | 8 |
| 6 Ben | Sure. | 1 |

- Ana 18, Ben 13, total 31. Share = 18 / 31 = **58%**.
- Yes/no: turn 1 starts with "How", no flag. Turn 5 has two: **5, 5**. Double: **5**. Hypothetical: **5** ("would you use", "do you like"; once).
- Probes: "tell me more" = **1**. Past events: "last month", "we paid" = **2**.
- Product first in turn 5; words before: 7 + 6 + 3 + 6 = 22; 22 / 31 = **71%**.

"Well, do you like it?" is not a yes/no flag (comma) but is hypothetical. "Okay so do you??" is yes/no, and double.

## Self-check

- Founder words + others' words = total; recount with a document word count, then adjust for hyphens.
- Every flagged turn is a founder turn. Re-read all question marks from the end upward.
- Read each flag in context before calling it a fault.
