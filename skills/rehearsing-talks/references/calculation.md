# Laughs per minute: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs

- Transcript: each cue starts with a time, `mm:ss` or `hh:mm:ss`, with or without brackets; decimals allowed; subtitle arrows accepted.
- Laughs marked by a person: `[laugh]`, `[laughs]`, `[laughter]` or the same in round brackets, optionally "audience laughter". Any case.
- Optional: talk end time; gap limit (default 60 seconds). Without an end, use the latest subtitle end time or the last timestamp.
- Laughs not marked: stop and ask. Never infer them.
- Over about 30 cues use the spreadsheet; do not count words by eye.

## Reading rules

- Ignore blank lines, the WEBVTT line and lines that are only a number. Other lines without a time join the previous cue; text before the first time is ignored.
- Seconds = hours x 3600 + minutes x 60 + seconds. Seconds must be below 60; so must minutes when hours are given.
- No times, times going backwards, or an end before the last time or at 0: error.
- A laugh happens at the start time of its cue. Two marks in one cue count as two.
- Words: remove laugh marks, then count runs of letters, digits, underscore, apostrophe or hyphen ("don't" = 1).

## Steps

1. Minutes = end seconds / 60, 2 decimals.
2. Laughs per minute = laughs / (end seconds / 60), 2 decimals.
3. Words per laugh = words / laughs, 1 decimal; none if no laughs.
4. Marks = 0, every laugh time, end. Each gap = next - previous. Longest gap: largest (tie: the later). Seconds to 1 decimal; show times as m:ss, cutting decimals.
5. List gaps **strictly** above the limit.
6. Minute row: laughs with time from 60i up to but not including 60(i + 1). Number of minutes = end / 60 rounded up; add one if the end is an exact minute and a laugh falls exactly on it.

## Spreadsheet (Google Sheets)

A seconds, B text (laugh marks included).
- Laughs C: `=LEN(REGEXREPLACE(REGEXREPLACE(LOWER(B2),"[\[(]\s*(audience\s+)?(laughs?|laughter)\s*[\])]","§"),"[^§]",""))`
- Clean text D: `=TRIM(REGEXREPLACE(REGEXREPLACE(LOWER(B2),"[\[(]\s*(audience\s+)?(laughs?|laughter)\s*[\])]"," "),"[^\p{L}\p{N}_'’-]+"," "))`
- Words E: `=IF(D2="",0,COUNTA(SPLIT(D2," ")))`. Sum C and E. Put 0, the laugh times and the end in column G; gaps `=G3-G2`, longest `=MAX(H:H)`.
- Minute row: `=SUMIFS(C:C,A:A,">="&60*i,A:A,"<"&60*(i+1))`.

## Worked example

0:00 "hello there"; 0:30 "joke one [laugh]"; 1:47 "joke two (laughter)". End 3:00, limit 60.
- Laughs at 30 and 107. 180 / 60 = 3.00 minutes; 2 / 3 = 0.67 per minute. Words 2 + 2 + 2 = 6; 6 / 2 = 3.0.
- Marks 0, 30, 107, 180: gaps 30, 77, 73. Longest 77 s, 0:30 to 1:47. Above 60: two. Minute row 1, 1, 0.
Subtitle example: 0:01 to 0:05 "hi [laugh]"; 0:50 to 1:00 "bye". End 60 s; 1 laugh; 1.0 per minute; 2 words per laugh; longest gap 59 s.

## Self-check

Gaps add up to the end time. The minute row adds up to the laughs. Gap count = laughs + 1.
