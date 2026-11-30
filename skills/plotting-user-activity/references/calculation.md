# Activity grid by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
Up to about 30 users and 28 days: build the grid by hand. More: the spreadsheet.

## Inputs
- Events: user_id, date (YYYY-MM-DD; a time after it is ignored), optional event and account. Optional event-name filter.
- end: last day shown; if not given, the latest date among matching rows. Days shown: 28 unless given, 1 or more.
- Optional seats table: account, seats (whole number).
- No matching rows or a bad date: stop. Rows after end are ignored; a user with only later rows is not shown.
- Show masked ids U0001, U0002 ... in row order. Real ids only on the founder's own machine when choosing people to call.

## Steps
1. Per user, unique value days up to end. Two events on one day are one day.
2. first, last; age = end - first + 1 days; active days = number of unique days.
3. days per week = active days / age x 7 (whole life, not the window), 1 decimal. quiet days = end - last.
4. Sort by first day, then user id. Number the masks in that order.
5. Grid: start day = end - days shown + 1. Per day: `@` first value day, `#` later value day, blank before the first day, `.` quiet day.
6. One value day only: among users with age 7 or more, how many have exactly 1 active day, over how many such users, and the percent.
7. If there are accounts or seats, per account (all accounts in events or seats, alphabetical; no account = "(none)"):
   - ever active = users with any value day, over seats ("?" if unknown). A user belongs to the last account named in their rows.
   - active last 28 days = users with a value day from end - 27 to end. Always 28 days, whatever the grid shows.
   - most active user = largest of (value days in that window / smaller of 28 and age x 7), 1 decimal.

## Spreadsheet
Events on sheet E: A user, B date. Sheet D, one row per user and day, end in cell Z1 of E:
`=UNIQUE(FILTER({E!A2:A,INT(E!B2:B)},E!A2:A<>"",INT(E!B2:B)<=E!Z1))` in Google Sheets. In Excel add a helper column C `=INT(B2)`, then
`=UNIQUE(FILTER(CHOOSE({1,2},E!A2:A5000,E!C2:C5000),(E!A2:A5000<>"")*(E!C2:C5000<=E!Z1)))`.
One row per user, id in A2 (last columns need real cells): B first `=MINIFS(D!B:B,D!A:A,A2)`; C last `=MAXIFS(D!B:B,D!A:A,A2)`;
D active `=COUNTIF(D!A:A,A2)`; E age `=E!$Z$1-B2+1`; F per week `=D2/E2*7`; G quiet `=E!$Z$1-C2`. Sort by B, then A.
Grid, dates in row 1 from H1: `=IF(H$1<$B2," ",IF(H$1=$B2,"@",IF(COUNTIFS(D!$A:$A,$A2,D!$B:$B,H$1)>0,"#",".")))`
One-day share: `=COUNTIFS(E2:E500,">=7",D2:D500,1)/COUNTIF(E2:E500,">=7")`.

## Worked example
Events: a on 1 Jan 2026 (twice, account X); b on 3 and 5 Jan (X); c on 13 Jan (Y); z on 1 Feb (Y). End 14 Jan, 14 days. Seats X 10, Q 5.
- z is after end: out. a: 1 day, age 14, 0.5 a week, quiet 13. b: 2 days, age 12, 2 / 12 x 7 = 1.2, quiet 9. c: 1 day, age 2, 3.5, quiet 1.
- U0001 `@.............`, U0002 `  @.#.........`, U0003: 12 blanks, then `@.`
- One value day: a and b have age 7 or more, a has one day: 1/2 = 50%. c is too new.
- Q: 0/5, active 0, 0.0. X: 2/10, active 2, most active 2 / 12 x 7 = 1.2. Y: 1/?, active 1, 1 / 2 x 7 = 3.5.

## Self-check
- Every row has exactly as many characters as days shown. `@` appears at most once (none if the first day is before the window).
- Count of `@` and `#` = active days, when the first day is inside the window.
- Ever active across accounts adds up to the users shown.
- Recount three users from the raw rows.
