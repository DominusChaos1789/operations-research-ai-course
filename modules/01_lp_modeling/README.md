# Module 01 — Modelling with Linear Programming

## Learning objectives
* Translate a verbal problem into decision variables, an objective and constraints.
* Solve two-variable LPs with the graphical (corner-point) method.
* Use SciPy `linprog` and PuLP to solve models of any size.
* Recognise classic model families: product mix, diet/blending, scheduling, multi-period finance.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 1 *What is OR?*, Ch. 2 *Modeling with Linear Programming* (2.1-2.4 and the applications in 2.4) |
| Hillier & Lieberman | *Introduction to Linear Programming* (prototype example, graphical method, additional examples) |
| Winston | *Introduction to Linear Programming* (graphical solution, special cases, formulation examples) |
| Williams | *Model Building in Mathematical Programming*, Ch. 1-3 |

## Key ideas
An LP has the form

    max (or min)  z = c1 x1 + ... + cn xn
    s.t.          ai1 x1 + ... + ain xn  (<=, =, >=)  bi      i = 1..m
                  xj >= 0

Three assumptions make it *linear*: **proportionality**, **additivity**, **divisibility**
(plus certainty of the data). When divisibility fails you need integer programming (Module 06).

**Fundamental theorem.** If an LP has an optimal solution, at least one optimal solution is a
*corner point* (vertex) of the feasible region. The graphical method — and the simplex method in
Module 02 — only examine corner points.

Special cases to recognise: **alternative optima** (objective parallel to a binding constraint),
**unbounded** solutions, **infeasible** models, and **redundant** constraints.

Modelling recipe:
1. *What do I decide?* → variables, with units (e.g. "barrels per week").
2. *What do I want?* → objective.
3. *What limits me?* → resources, demand, policy, logical balance (inflow = outflow).
4. Check units in every constraint and every term of the objective.

## Lab (`lab.py`)
The workshop model (tables `x1`, chairs `x2`):

    max 30 x1 + 20 x2   s.t.  2x1 + x2 <= 100,  x1 + x2 <= 80,  x1 <= 40,  x >= 0

The lab enumerates every intersection of two constraint lines, keeps the feasible ones
(the corner points), picks the best, draws the region to `figures/m01_workshop.png`, and
confirms the result with SciPy and PuLP. Optimum: **x = (20, 60), z = 1800**; carpentry and
finishing are binding (shadow price $10/h each) and the table-market limit is not.

## Exercises
**E1.1 Diet (graphical).** A feed mill blends corn ($0.30/kg, 9% protein, 2% fiber) and soybean meal
($0.90/kg, 60% protein, 6% fiber). A daily batch of at least 800 kg must contain at least 30%
protein and at most 5% fiber. Formulate, plot and find the minimum-cost blend.

**E1.2 Product mix.** Three router models earn $40 (basic), $55 (pro) and $70 (deluxe). Assembly
uses 1, 2, 3 h per unit (240 h available); testing uses 2, 1, 2 h (220 h available). A contract
requires at least 20 deluxe units, and basic units cannot exceed twice the number of pro + deluxe
units. Maximise profit.

**E1.3 Shift scheduling.** A hospital needs at least 4, 8, 10, 7, 12, 4 nurses in the six 4-hour
blocks starting at 00:00, 04:00, ..., 20:00 (the day repeats). Each nurse works 8 consecutive
hours. Minimise the number of nurses. Why must the variables be integer?

**E1.4 Multi-period investment.** You have $100,000 at the start of year 1. Investment A (1-year
bond, 6%) is available every year; investment B (3-year note, 21% total, available only in
year 1, max $50,000). Uninvested cash earns nothing. Maximise the money available at the start
of year 4.

**E1.5 (books).** Taha Problem Set 2.4 (several applications of your choice), Hillier &
Lieberman's formulation problems for this chapter, and Winston's blending and scheduling
problems. Solve each with PuLP.

## AI corner
Ask an LLM: *"Here is my formulation of [problem]. List any constraint that is missing or any
unit that is inconsistent. Do not solve it."* Then verify every claim yourself — LLMs are useful
critics of formulations but can invent constraints that are not in the text. Module 14 automates
this workflow and shows how to check it.

<details><summary>Answers</summary>

* E1.1: corn ≈ 470.59 kg, soybean ≈ 329.41 kg, cost ≈ $437.65 (protein and total-weight constraints binding).
* E1.2: basic = 60, pro = 60, deluxe = 20, profit = $7,100.
* E1.3: 26 nurses (one optimum: 10 start at 04:00, 12 at 12:00, 4 at 20:00). Fractional nurses are meaningless.
* E1.4: $50,000 in B, $50,000 in A rolled over each year → $120,050.80.
</details>
