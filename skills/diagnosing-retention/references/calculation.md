# Cohort retention by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Over about 30 users or 100 events, use the spreadsheet; do not count in your head.

## Inputs
- user_id and date (YYYY-MM-DD), one row per VALUE event. Any time after the date is ignored.
- period: week (Monday to Sunday) or month. end: last day of data; if not given, the latest date in the file.
- No rows or a bad date: stop. Events after end are removed first.

## Definitions
- Week number = whole part of (spreadsheet date - 2) / 7. Month number = year x 12 + month - 1.
- last complete period = period number of (end + 1 day) - 1. The unfinished period is dropped.
- A user's cohort = period of the first event. Users whose cohort is after the last complete period are left out.
- A user counts once per period, however many events.
- age k = period - cohort. Cohort c has cells for k = 0 to last - c.

## Steps
1. Cohort cell = users of that cohort with an event at age k / cohort size. Size = users at age 0.
2. Pooled curve at age k: over cohorts old enough to have age k, sum of counts / sum of sizes. The group differs by column: picture only.
3. Verdict: for h = the oldest age in the curve, then h-1, ... down to 4:
   - group = cohorts that have age h; n = their users. n below 30: try the next h.
   - rates r0..r3 for ages h-3, h-2, h-1, h, all for this SAME group (sum of counts / n).
   - r3 = 0: "reached zero by period h". Stop.
   - drop = (r0 - r3) / r0; if r0 = 0, drop = 1.
   - drop below -5%: rising. Drop of 10% or less: looks flat. Otherwise still falling.
   - Use the first h that has 30 users; report h, n and the four rates.
4. No h works: "not enough data: need at least 30 users observed for 5 or more complete periods".
Show whole percent; decide on unrounded numbers.

## Spreadsheet
A user_id, B date (a real date), events after end deleted, data in rows 2-5000. Put end in J1.
- J2 last, weekly: `=INT((J1+1-2)/7)-1`; monthly: `=YEAR(J1+1)*12+MONTH(J1+1)-2`.
- C2 period: `=INT((INT(B2)-2)/7)`, or `=YEAR(B2)*12+MONTH(B2)-1`.
- D2 cohort: `=MINIFS(C$2:C$5000,A$2:A$5000,A2)`. E2 age: `=C2-D2`.
- F2 first row for this user and period: `=IF(COUNTIFS(A$2:A2,A2,C$2:C2,C2)=1,1,0)`. Fill C to F to the last data row only.
- L2 cohort list: every cohort number from the smallest to J2, one per row. N1 rightwards: ages 0, 1, 2 ...
- M2 size: `=SUMIFS($F:$F,$D:$D,$L2,$E:$E,0)`.
- N2 count: `=IF($L2+N$1>$J$2,"",SUMIFS($F:$F,$D:$D,$L2,$E:$E,N$1))`, fill right and down. Divide by $M2 for percent.
- Group n for horizon h: `=SUMIFS(M:M,L:L,"<="&(J2-h))`. Count at age k: `=SUMIFS(N:N,L:L,"<="&(J2-h))` with the column of age k.
- Week label: `=L2*7+2` formatted as a date (the Monday).

## Worked example
100 users, numbered 0 to 99, first active Monday 2026-01-05; at age k the users below 100 - 12k return, up to age 7; end Sunday 2026-03-01.
- End + 1 day is a Monday, so the week of 23 Feb is complete. One cohort, ages 0 to 7.
- Counts 100, 88, 76, 64, 52, 40, 28, 16.
- h = 7: n = 100. r = 52%, 40%, 28%, 16%. Drop = (52 - 16) / 52 = 69%: still falling.
Variants: the same 20 users return every week: 20%, 20%, 20%, 20%, drop 0, looks flat. Nobody returns: reached zero by period 7.
One user in all: n never reaches 30: not enough data.

## Self-check
- Age 0 is always 100%. No cell above 100%. Cohort sizes sum to users included.
- Monday 5 Jan and Sunday 11 Jan 2026 share a week; Monday 12 Jan does not.
- Recount one cohort and five users by hand from the raw rows.
