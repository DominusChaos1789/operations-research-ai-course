# Module 03 — Duality and Sensitivity Analysis

## Learning objectives
* Write the dual of any LP and interpret dual variables as resource prices.
* Apply weak/strong duality and complementary slackness.
* Read shadow prices, reduced costs and ranging (allowable increase/decrease) from the optimal tableau.
* Answer "what-if" questions without re-solving.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 3.6 *Sensitivity analysis*; Ch. 4 *Duality and Post-Optimal Analysis* |
| Hillier & Lieberman | *Duality Theory*; *Linear Programming under Uncertainty* (sensitivity analysis) |
| Winston | *Sensitivity Analysis: An Applied Approach*; *Sensitivity Analysis and Duality* |

## Key ideas
Primal (max, ≤) and dual (min, ≥):

    max c^T x  s.t. A x <= b, x >= 0        <->        min b^T y  s.t. A^T y >= c, y >= 0

* **Strong duality:** optimal z* = w*. **Complementary slackness:** `y_i · slack_i = 0` and
  `x_j · (reduced cost)_j = 0`.
* **Shadow price** `y_i`: change in z per unit increase of `b_i`, valid inside the **RHS range**.
* **Reduced cost** of a non-basic variable: how much its objective coefficient must improve
  before it becomes worth producing.
* **Cost range** of a basic variable: interval of `c_j` in which the current solution stays optimal.
* **Pricing out a new activity:** a new product with column `a` and profit `c` is attractive iff
  `c > y^T a`.

## Lab (`lab.py`)
`orlib.sensitivity.report` prints the full sensitivity table for the workshop model, then the lab
solves the dual with HiGHS, checks strong duality and complementary slackness, and verifies the
finishing shadow price ($10) by re-solving with 81 finishing hours.

## Exercises
A bakery makes batches of bread (x1), cakes (x2) and pies (x3) with profits $12, $18, $15.
Oven: 2, 4, 3 h (60 h available); labour: 3, 2, 2 h (50 h); flour: 1, 2, 1 sacks (24 sacks).

**E3.1** Solve the primal, write and solve the dual, and verify strong duality.
**E3.2** Give the range of each profit coefficient that keeps the plan optimal. How much must the
cake profit rise before cakes are produced?
**E3.3** Give the shadow price and RHS range of each resource. Which resource is not scarce?
**E3.4** 6 extra oven hours can be rented for $2.50/h. Should the bakery rent them?
**E3.5** A new product, muffins, earns $14 per batch and uses 2 oven h, 1 labour h and 1 sack.
Price it out with the dual values; then re-solve to confirm.
**E3.6 (books).** Taha Problem Sets 3.6 and 4.2-4.5; Winston's sensitivity problems using a
solver report (compare with `report()`).

## AI corner
Give an LLM the sensitivity report and ask it to write a one-paragraph recommendation for a
manager. Check: does it use shadow prices **only inside their ranges**? A common error (by humans
and models) is extrapolating a shadow price beyond the allowable increase.

<details><summary>Answers</summary>

* E3.1: bread = 6, cakes = 0, pies = 16, z = $312; dual y = (4.2, 1.2, 0), w = 312.
* E3.2: bread [10, 15], cakes (−∞, 19.2] → cake profit must rise by $1.20; pies [14.25, 18].
* E3.3: oven $4.20 in [33.3, 70]; labour $1.20 in [40, 60]; flour $0 (slack) in [22, ∞).
* E3.4: 66 h is inside the range → gain 6 × 4.20 = $25.20 > $15 → rent.
* E3.5: reduced cost = 2(4.2) + 1(1.2) − 14 = −4.4 < 0 → produce muffins; new optimum z = $348 (12 pies, 12 muffins).
</details>
