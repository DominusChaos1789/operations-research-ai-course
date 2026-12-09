# Module 08 — Inventory Models

## Learning objectives
* Derive and apply the EOQ model, its reorder point and its sensitivity.
* Extend EOQ to planned shortages and quantity discounts.
* Make single-period decisions under uncertain demand (newsvendor) and size safety stocks.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 13 *Inventory Modeling* (EOQ models, dynamic EOQ); Ch. 16 *Probabilistic Inventory Models* (continuous review, single-period models) |
| Hillier & Lieberman | *Inventory Theory* |
| Winston | *Deterministic EOQ Inventory Models*; *Probabilistic Inventory Models* |

## Key ideas
* **EOQ:** total cost per unit time `TC(Q) = K D / Q + h Q / 2` → `Q* = sqrt(2KD/h)`.
  The cost curve is *flat* near Q*: ordering 20% too much costs < 2% extra.
* **Reorder point:** with lead time L shorter than the cycle t0, reorder at `L·D`; otherwise use the
  effective lead time `L_e = L − n·t0` (Taha's convention).
* **Planned shortages:** `Q* = sqrt(2KD/h) · sqrt((p+h)/p)`, max backorder `S* = Q* h/(p+h)`.
* **All-units discounts:** for each price tier compute EOQ, push it up to the tier's minimum, and
  compare total cost *including the purchase cost* `D·price`.
* **Newsvendor:** order the quantile `F(Q*) = c_u / (c_u + c_o)` (critical ratio) where
  `c_u` = profit lost per unit short, `c_o` = loss per unit left over.
* **Safety stock** for a cycle-service level α: `SS = z_α σ_d sqrt(L)`.

## Lab (`lab.py`)
A café's coffee: EOQ and reorder point, the same model with backorders, a 3-tier discount
schedule (the $11 tier wins at 1,000 kg even though its EOQ is only ~295 kg), and a newsvendor
decision for fresh croissants.

## Exercises
**E8.1** D = 100 units/day, K = $100, h = $0.02/unit/day, lead time 12 days. Find Q*, the cycle
length, the reorder point (careful: L > t0) and the daily cost.

**E8.2** D = 5,000/yr, K = $80, h = $2. What is the percentage cost penalty of ordering 1.2·Q*?

**E8.3** D = 1,200/yr, K = $60, h = $4, backorder cost p = $20/unit/yr. Find Q*, S* and the cost.

**E8.4** D = 4,000/yr, K = $75, holding 20% of price per year; price $5.00 (any qty), $4.80 (≥ 500),
$4.60 (≥ 2,000). Best order quantity?

**E8.5** Newsvendor: price $10, cost $6, salvage $2, goodwill loss $3 per unit short,
demand ~ N(500, 100²). Optimal order?

**E8.6** Daily demand ~ N(40, 8²), lead time 9 days. Safety stock and reorder point for a 95% cycle service level.

**E8.7 (books).** Taha Problem Sets in Ch. 13 (EOQ with price breaks, multi-item with storage
limitation — formulate it with PuLP or Lagrange multipliers) and Ch. 16 (newsvendor variants).

## AI corner
Ask an LLM to *derive* the EOQ formula step by step and check each derivative. Then ask it what
assumptions EOQ makes and which ones fail for your favourite real store — a good discussion
starter for the capstone.

<details><summary>Answers</summary>

* E8.1: Q* = 1,000, t0 = 10 days, L_e = 2 days → reorder at 200 units, $20/day.
* E8.2: Q* = 632.5, TC* = 1,264.91, TC(1.2Q*) = 1,285.99 → +1.67%.
* E8.3: Q* = 207.8, S* = 34.6, TC = $692.82/yr.
* E8.4: order 2,000 at $4.60 → total $19,470/yr.
* E8.5: critical ratio 0.6364 → Q* ≈ 535.
* E8.6: SS ≈ 39.5, reorder point ≈ 399.5.
</details>
