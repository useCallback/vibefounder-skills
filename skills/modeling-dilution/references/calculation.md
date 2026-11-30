# SAFE conversion and dilution by hand

Post-money SAFEs only. Use the direct formula below, not shortcuts such as adding percents.

## Inputs
- Holders and shares (zero or more; issued options count as holders). `pool0` = unissued pool now (missing means 0). Base = all holders + pool0, above zero.
- Each SAFE: `amount` (above zero); `cap` (post-money) and `mfn_cap` (only if the holder adopted one), above zero; `discount` (0 up to but not 1; 0.20 = 20% off; missing means 0). With no cap and no discount it converts at the round price. With two caps use the **lower**.
- Round: `investment`, `pre_money` (above zero), `post_pool_percent` (missing means 0). Any pool increase sits in the pre-money.
Missing amount, cap or round number: ask.

## Stop first if
- pool% + investment ÷ (pre + investment) is 100% or more.
- Capped SAFEs alone (sum of amount ÷ lower cap, over all SAFEs with a cap) claim 100% or more.

## Steps
n = investment ÷ (pre + investment). q = post_pool_percent ÷ 100.
1. **First guess.** A capped SAFE uses its cap if cap < pre × (1 − discount); otherwise it uses the round price less discount. Assume no pool increase.
2. K = sum of amount ÷ cap over SAFEs using a cap. U = sum of amount ÷ (pre × (1 − discount)) over all others.
3. P = pre-money shares including the pool increase:
   - No pool increase: P = base ÷ (1 − K − U). Increase = 0.
   - Pool increase: P = (base − pool0 × (1 − K)) ÷ ((1 − q ÷ (1 − n)) × (1 − K) − U). Increase = q × P ÷ (1 − n) − pool0.
   - If the bottom is 0 or less: stop, "no stable conversion: SAFEs are too large for this valuation".
4. C = P − increase (company capitalization: base + SAFE shares).
5. **Check the guesses.** A SAFE uses its cap only if cap ÷ C < pre × (1 − discount) ÷ P. A pool increase is needed if q × P ÷ (1 − n) > pool0. If anything changed, go back to step 2 with the new choices. Once the pool case applies, keep it. It settles in about three rounds; if not after ten, stop and say so.
6. Price = pre ÷ P. SAFE shares: amount × C ÷ cap, or amount ÷ (price × (1 − discount)). New investor = investment ÷ price. Total = P + new investor shares.
7. After % = shares ÷ total. Before % = shares ÷ base. Final pool = pool0 + increase. SAFE ownership before new money = all SAFE shares ÷ C. Effective SAFE price = amount ÷ its shares.

## Rounding
Keep full precision. Then shares whole, percents 4 decimals, prices 6.

## Worked example 1: one capped SAFE
Founders 4,500,000 each, SAFE 500,000 at 5,000,000 cap, round 2M on 8M pre.
- 5M < 8M: cap. K = 0.10, U = 0. P = 9,000,000 ÷ 0.9 = 10,000,000 = C. Check 5M ÷ 10M = 0.50 < 0.80: yes.
- Price 0.80. SAFE 500,000 × 10M ÷ 5M = 1,000,000. New 2,500,000. Total 12,500,000.
- Founders 36% each, SAFE 8%, new investor 20%. SAFE before new money 10%.

## Worked example 2: two SAFEs and a pool increase (Nathoo)
Founders 9,250,000, options 650,000, pool0 100,000 (base 10,000,000). SAFEs 500,000 and 1,000,000, both cap 10M. Round 5M on 15M pre, pool 10%.
- n = 0.25, q = 0.10. Cap 10M < 15M: both cap. K = 0.15, U = 0.
- No increase: P = 10M ÷ 0.85 = 11,764,706; 0.1 × P ÷ 0.75 = 1,568,627 > 100,000, so increase.
- P = (10,000,000 − 100,000 × 0.85) ÷ ((1 − 0.133333) × 0.85) = 9,915,000 ÷ 0.736667 = 13,459,276.
- Increase 0.133333 × P − 100,000 = 1,694,570. C = 11,764,706. Cap price 10M ÷ C = 0.85; round price 15M ÷ P = 1.114473. Cap holds.
- SAFEs 588,235 and 1,176,471. New 5M ÷ 1.114473 = 4,486,425. Total 17,945,701.
- Founders 51.5444%, options 3.6220%, SAFEs 3.2779% and 6.5557%, pool 10%, new investor 25%.

## Worked example 3: the pool changes which price applies
Founders 10,000,000; SAFEs 500,000 at cap 7.9M and 500,000 at cap 12M; round 2M on 8M pre, pool 10%.
- Guess: D cap (7.9 < 8), E round price. K = 0.063291, U = 0.0625. P = 11,438,914. Pool needed 0.125 × P = 1,429,864 > 0, so there is an increase. C = P here; 7.9M ÷ C = 0.6906 < 8M ÷ P = 0.6994: D stays cap.
- Pool case: P = 10M ÷ (0.875 × 0.936709 − 0.0625) = 13,207,941; increase 1,650,993; C = 11,556,949. D: 7.9M ÷ C = 0.6836, round 8M ÷ P = 0.6057. D switches to the round price.
- Again: K = 0, U = 0.125. P = 10M ÷ (0.875 − 0.125) = 13,333,333; increase 1,666,667; C = 11,666,667. Round price 0.60 is below both cap prices. Settled.
- SAFEs 833,333 each (5%). New 3,333,333 (20%). Founders 60%, pool 10%. Total 16,666,667.

Discount only: founders 9,000,000, SAFE 400,000 at 20% off, 2M on 8M: U = 0.0625; P = 9,600,000; price 0.833333; SAFE 600,000 shares (5%); founders 75%.

## Self-check
- All rows total 100%. New investor = n exactly. Pool = q if there was an increase.
- Total shares × price = pre + investment.
- Holders + SAFEs + final pool + new investor = total shares.
- If all SAFEs use caps, their ownership before new money = K exactly.
Not modeled: pre-money SAFEs, notes with interest, pro rata, side letters, warrants.

## Rules for the agent
- Show each step with its numbers; do not jump to the answer. Round only where stated.
- Recompute a second way (Self-check). If the two differ, find the error before reporting.
- Never guess a number. If an input is missing, ask, or leave that result out and say so.
- Label the result: "calculated without a program; check before relying on it".
