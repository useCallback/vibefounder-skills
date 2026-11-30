# Commission simulation by hand

Rules for the agent: show every step with its numbers. Compute the result a second way (see Self-check); if the two differ, find
the slip before reporting. Never guess a missing number. Label the result "calculated without a program; check before relying on it".
One metric at a time; repeat for a second metric.

## Inputs
- base, variable (target commission), quota: numbers 0 or more; quota above 0. One currency and period.
- tiers: upper limit (share of quota) and multiplier. Marginal: each rate applies only inside its own slice. Limits must rise; the last tier, and only the last, has no limit. No tiers: one tier, multiplier 1.
- cap: optional limit on commission. giant deal: optional, adds a fifth case.
- gross margin (1 if absent), share of sold value collected in cash before commission is paid (1), share later lost (0): each 0 to 1. clawback: yes or no.
Missing pay numbers: leave blank and ask. Outside these limits: stop.

## Steps
1. On-target pay = base + variable. Quota to on-target pay = quota / that, 2 decimals (none when it is 0).
2. rate = variable / quota.
3. Cases, sold = 1%, 50%, 100% and 300% of quota, plus the giant deal if given.
4. Commission: start with floor 0. For each tier: top = limit x quota (last tier: the sold amount, or the floor if higher).
   Add larger of 0 and (smaller of sold and top, minus floor) x rate x multiplier. Then floor = top.
5. With a cap: commission = smaller of that and cap.
6. Total pay = base + commission. Commission % = 100 x commission / sold (none if sold is 0).
7. After churn = commission x (1 - share lost) with clawback; otherwise the same commission.
8. Flags, all strict (equal does not flag), tested on unrounded numbers:
   - commission > sold x cash share: "commission exceeds cash collected"
   - after churn > sold x (1 - share lost) x gross margin: "commission exceeds gross profit that stays"
   - commission > 5 x variable: "payout over 5x target variable (house rule): check windfall terms"
Show 2 decimals.

## Spreadsheet
Sold in A2, rate in B1; per tier floor F2, top G2, multiplier H2: `=MAX(0,MIN($A$2,G2)-F2)*$B$1*H2` (huge number as the last top); add the tiers; with a cap `=MIN(cap,total)`.

## Worked example
Base 80,000, variable 80,000, quota 800,000; tiers to 100% x1, above x1.5; giant deal 4,000,000; margin 0.75; cash share 0.05; share lost 0.4; clawback yes.
Rate 10%. On-target pay 160,000; quota / pay = 5.

| Case | Sold | Commission | Total pay | % | After churn |
|---|---|---|---|---|---|
| 1% | 8,000 | 800 | 80,800 | 10 | 480 |
| 50% | 400,000 | 40,000 | 120,000 | 10 | 24,000 |
| 100% | 800,000 | 80,000 | 160,000 | 10 | 48,000 |
| 300% | 2,400,000 | 80,000 + 1.6M x 15% = 320,000 | 400,000 | 13.33 | 192,000 |
| giant | 4,000,000 | 80,000 + 3.2M x 15% = 560,000 | 640,000 | 14 | 336,000 |

- Cash flag: 5% of sold is 400, 20,000, 40,000, 120,000, 200,000; every commission is above it, so all five flag.
- Profit flag at 300%: 192,000 against 2.4M x 0.6 x 0.75 = 1,080,000: no flag; none in the other cases.
- 5x flag: 5 x 80,000 = 400,000: only the giant deal.
- With a cap of 100,000, a 4,000,000 sale pays 100,000.

## Self-check
- At 100% with first multiplier 1, commission equals variable.
- Commission never falls as sold rises. Slices used add up to sold.
- Second way for 300%: 2.4M x 15% - 800,000 x 5% = 320,000.
