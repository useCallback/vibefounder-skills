# Calculation: pull rate and interval

Work by hand or in a spreadsheet and show each step with its numbers. Never guess a number: ask for it, or write "not given". Keep full precision until the last step; a value exactly halfway rounds to the even digit. Recompute a second way with the self-check before reporting. Label the result: "calculated without a program; check before relying on it".

## Inputs

One row per event: id, person, code (PULL, POLITE, REJECT or UNTESTED), connected (yes or no; friend, batchmate, investor network or similar), cost (any of money, data, time, reputation; counted for PULL only).

Stop and ask if there are no events, a code or cost is not on the list, a person is missing, or connected is not yes or no. Do not guess a code. Over about 30 events use a spreadsheet.

## Steps

1. Pull events = number of PULL events. Costly pulls = PULL events with at least one cost. Count events here, from connected people too. Report costly / pulls.
2. Make one row per person. If any of their events is connected, the person is connected.
3. A person's code is the strongest of their events: PULL, then REJECT, POLITE, UNTESTED (house rule).
4. Count people by code, separately for unconnected and connected.
5. Unconnected only: k = PULL people; n = PULL + POLITE + REJECT. UNTESTED is left out; POLITE counts as zero.
6. If n = 0 report "no tested unconnected people": no rate, no interval.
7. Pull rate = 100 x k / n, 1 decimal, always beside k/n.
8. 95% Wilson interval. With z = 1.96 and z^2 = 3.8416:
   - p = k / n. Centre = (p + z^2 / (2n)) / (1 + z^2 / n).
   - Half-width = z x sqrt(p(1 - p) / n + z^2 / (4 n^2)) / (1 + z^2 / n).
   - Low = max(0, centre - half-width); high = min(1, centre + half-width).
   - Report as percentages, 1 decimal.
9. Mark a small sample when n is under 10.

## Spreadsheet

Events: person in A, code in B, connected in C, row 2 on. For person E2 (make the list with UNIQUE or by hand):
- Connected `=COUNTIFS(A:A,E2,C:C,"yes")>0`
- Code `=IF(COUNTIFS(A:A,E2,B:B,"PULL")>0,"PULL",IF(COUNTIFS(A:A,E2,B:B,"REJECT")>0,"REJECT",IF(COUNTIFS(A:A,E2,B:B,"POLITE")>0,"POLITE","UNTESTED")))`

Interval, k in J2 and n in K2:
- Low: `=MAX(0,(J2/K2+3.8416/(2*K2)-1.96*SQRT(J2/K2*(1-J2/K2)/K2+3.8416/(4*K2^2)))/(1+3.8416/K2))`
- High: `=MIN(1,(J2/K2+3.8416/(2*K2)+1.96*SQRT(J2/K2*(1-J2/K2)/K2+3.8416/(4*K2^2)))/(1+3.8416/K2))`

## Worked example 1 (from events)

Events: a POLITE; a PULL with money; b POLITE; c REJECT; d UNTESTED; f PULL, connected, no cost. Others unconnected.

- Pull events 2, costly 1: costly pulls **1/2**.
- People: a PULL, b POLITE, c REJECT, d UNTESTED; f PULL (connected).
- Unconnected k = 1, n = 1 + 1 + 1 = 3. Rate **1/3 = 33.3%**, small sample.
- z^2/(2n) = 0.64027; z^2/n = 1.28053. Centre = (0.33333 + 0.64027) / 2.28053 = 0.42692.
- Root: 0.07407 + 0.10671 = 0.18078; sqrt = 0.42519. Half-width = 1.96 x 0.42519 / 2.28053 = 0.36543.
- Interval **6.1% to 79.2%**.

## Worked example 2 (k 17, n 20)

p = 0.85. z^2/(2n) = 0.09604; z^2/n = 0.19208. Centre = 0.94604 / 1.19208 = 0.79360. Root: 0.006375 + 0.002401 = 0.008776; sqrt = 0.09368. Half-width = 0.18361 / 1.19208 = 0.15403. Interval **64.0% to 94.8%**. Also: 0 of 10 gives 0 to 27.8%; 5 of 5 gives 56.6% to 100%.

## Self-check

- Code counts over both groups add to the number of distinct people.
- k <= n; costly <= pulls; k/n lies inside the interval; both ends are within 0-100%.
- Reverse: rate x n / 100 = k. Centre is the midpoint of low and high when neither end was cut.
- Recount codes from the notes in the opposite order.
