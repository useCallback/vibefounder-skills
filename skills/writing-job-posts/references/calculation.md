# Job post check: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- The post split into sections, each one of: sell, role, requirements, tradeoffs, conditions, process. Requirements and trade-offs as list items; other text as text.
- No sections, an empty section, or another section type: fix first. Missing content: ask; do not invent pay or perks.
- Count words in the spreadsheet or a word processor, not by eye, over about 100 words.

## Steps

1. Words per section = text plus items, split on spaces. Headings and list marks do not count. Sections of one type are added together.
2. Total = all sections. Sell share % = 100 x sell words / total, 1 decimal; test the unrounded share.
3. Count requirement items and trade-off items.
4. Issues:
   - share below 30: "sell section is under 30% of the words"
   - no requirement items: "list requirements as items"
   - more than 6 requirements: "more than 6 requirements (house rule)"
   - no trade-off item: "no explicit trade-off"
   - no conditions section: "no conditions section (pay, place, hours)"
5. Search for the phrases below, ignoring case. Report each vague phrase once; report every risky match with its reason.

## Vague phrases (anywhere, even inside a longer word)

fast-paced environment; wear many hats; team player; self-starter; passionate about; competitive salary; dynamic team; world-class; best-in-class; integrity; innovative.

## Wording to review (whole words only; "history" is not "his")

| Find | Reason |
|---|---|
| young; youthful; digital native; recent grad, grads, graduate, graduates; "under" + a two-digit number | age |
| native speaker; native English speaker; mother tongue; no accent | language: state the level the work needs |
| citizen, citizens, national or nationals + "only"; citizenship required | citizenship: confirm a legal reason with counsel |
| he; his; salesman; salesmen; chairman; guys | gendered wording |
| able-bodied; able bodied; physically fit | disability: name the actual task |
| single; unmarried; no kids; no children; no family commitments | family status: if meant that way, state hours instead |
| culture fit; cultural fit | culture fit: name the behavior |
| rock star; rockstar; ninja | slang that says nothing about the work |

Flags are prompts for a person ("single" often means "one"), not legal findings. The lists cannot find every problem.

## Spreadsheet

Type in A, text in B, one row per paragraph or item.
- Words C `=IF(TRIM(B2)="",0,LEN(TRIM(B2))-LEN(SUBSTITUTE(TRIM(B2)," ",""))+1)`; share `=ROUND(100*SUMIF(A:A,"sell",C:C)/SUM(C:C),1)`.
- Items `=COUNTIF(A:A,"requirements")`. Find (Google Sheets) `=REGEXMATCH(LOWER(B2),"\b(he|his|salesman|salesmen|chairman|guys)\b")`.

## Worked example

Sell: "one two three". Role: "a b c d e young team player".
- 3 + 8 = 11 words. 300 / 11 = 27.3%. Requirements 0, trade-offs 0.
- Issues: under 30%; list requirements; no trade-off; no conditions. Vague: team player. Review: young (age).

## Self-check

Section words add to the total. Search each list once from the top and once from the bottom of the post. Quote the exact matched words. Read "The history of this chemistry": it must give no flags.
