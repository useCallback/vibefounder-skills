# Review load and dependencies: calculation by hand

Show every step. Recompute a second way. Label the result "calculated without a program; check before relying on it". Never guess a number: ask, or mark it unknown. Round only where stated; a last-digit difference on an exact half is acceptable.

## Inputs, per project

- Name (unique), owner, review cadence in weeks (only 1, 2, 4, 8 or 12), minutes per review (above 0), depends on, status (green, yellow or red; ship date only).
- No projects, a missing or repeated name, or a bad cadence, minutes or status: stop and ask. A missing owner is a warning, not an error.
- Over about 30 projects, use the spreadsheet below; check loops by hand.

## Steps

1. Weekly minutes per project = minutes / cadence. Sum, divide by 60 = review hours per week, 2 decimals.
2. Projects per owner: count. No owner: warning "no owner (has its advocate left?)".
3. Count green, yellow and red.
4. Dependencies: for each project, take each distinct name it depends on and add 1 to that name. Sort by count, largest first, then name A to Z.
5. A dependency that is not in the inventory: warning. It still counts in step 4.
6. Circular dependencies, using inventory projects only:
   - write project -> the projects it depends on;
   - repeat: cross out every project whose remaining dependencies are none, and remove it from the others; stop when a round removes nothing (at most as many rounds as projects);
   - then, among the rest, cross out any project on which no remaining project depends; repeat until stable;
   - a project left may still only sit between two loops. For each, follow arrows from it; it is circular only if you can return to it. Depending on itself counts.
   - List circular names A to Z in one warning.

## Spreadsheet

A name, B owner, C cadence, D minutes, E status; dependency pairs on a second sheet without duplicates (A project, B depends on).
- Hours `=ROUND(SUMPRODUCT(D2:D100/C2:C100)/60,2)` (only filled rows). Owner `=COUNTIF(B:B,"Ana")`. Status `=COUNTIF(E:E,"red")`.
- Depended on `=COUNTIF(Sheet2!B:B,A2)`. Missing `=IF(COUNTIF(A:A,Sheet2!B2)=0,"not in inventory","")`.

## Worked example

A: every week, 60 min, depends on B. B: 4 weeks, 60 min, depends on A. C: 2 weeks, 90 min, depends on A and Z. All green, owner a.
- 60/1 + 60/4 + 90/2 = 60 + 15 + 45 = 120 min = 2.0 hours per week.
- Owner a: 3. Status: green 3. Depended on: A 2, B 1, Z 1.
- Warnings: C depends on Z, not in the inventory; circular dependency A, B.
- Loop check: no project has zero inventory dependencies. Nothing depends on C: cross it out. A -> B -> A returns. C only leads to a loop, so it is not circular.

## Self-check

Second way: minutes per 12 weeks = sum of minutes x 12 / cadence, divided by 12. Here (720 + 180 + 540) / 12 = 120. Owner counts + missing owners = projects. Status counts = projects. Dependency counts = distinct pairs.
