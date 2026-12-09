# Module 02 — The Simplex Method

## Learning objectives
* Convert an LP to standard (equation) form with slack, surplus and artificial variables.
* Execute the tableau simplex: entering variable, minimum-ratio test, pivot.
* Use the two-phase method for `>=` and `=` constraints; detect infeasibility and unboundedness.
* Understand degeneracy and cycling, and how Bland's rule prevents it.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 3 *The Simplex Method and Sensitivity Analysis*: 3.1-3.5 (standard form, transition from graphical to algebraic, simplex, artificial starting solution, special cases) |
| Hillier & Lieberman | *Solving Linear Programming Problems: The Simplex Method*; *The Theory of the Simplex Method* |
| Winston | *The Simplex Algorithm and Goal Programming* |
| Bertsimas & Tsitsiklis | Ch. 3 *The simplex method* (for the theory of degeneracy and anticycling) |

## Key ideas
* A **basic solution** sets n−m variables (non-basic) to zero and solves for the m basic ones.
  Basic *feasible* solutions are exactly the corner points of Module 01.
* **Optimality (max problem):** all reduced costs in row z are ≥ 0.
  **Entering variable:** most negative reduced cost (Dantzig) or smallest index with negative
  reduced cost (Bland). **Leaving variable:** minimum ratio RHS / positive column entry.
* **Unbounded** if the entering column has no positive entry. **Degenerate** if a basic variable
  is zero — the objective may stall, and with an unlucky rule the method can *cycle* forever.
* **Two-phase method.** Phase I minimises the sum of artificial variables; if the minimum is
  positive the LP is **infeasible**. Phase II starts from the feasible basis found.
* Row z of the final tableau contains the **dual values** (shadow prices) in the slack columns —
  the bridge to Module 03.

## Lab (`lab.py`)
1. The workshop LP solved tableau by tableau (`simplex_max(..., verbose=True)`); compare each
   tableau with the corner points visited in Module 01: (0,0) → (40,0) → (40,20) → (20,60).
2. An unbounded model.
3. A minimisation with `=` and `>=` constraints solved by `two_phase` and checked with HiGHS.
   Note that it has **alternative optima** (two different x with z = 36).

`orlib/simplex.py` is ~170 lines — read it next to Taha's algorithm description.

## Exercises
**E2.1** Solve by hand with the tableau method, then check with `simplex_max(..., verbose=True)`:

    max 3x1 + 2x2 + 4x3   s.t.  x1 + x2 + 2x3 <= 4,   2x1 + x3 <= 5,   2x1 + 2x2 + x3 <= 7,   x >= 0

**E2.2** Show that `max 2x1 + x2` s.t. `x1 − x2 <= 10`, `2x1 − 3x2 <= 40`, `x >= 0` is unbounded.
Which tableau column reveals it?

**E2.3** Two-phase method: `min 2x1 + 3x2` s.t. `x1 + x2 >= 4`, `x1 + 3x2 >= 6`, `x1 <= 5`, `x >= 0`.

**E2.4** Show with Phase I that `x1 + x2 <= 2`, `x1 + x2 >= 5` is infeasible.

**E2.5 Cycling.** Run Beale's classic example (in `exercises.py`) with the Dantzig rule and with
Bland's rule. Explain why one never terminates.

**E2.6 (books).** Taha Problem Sets 3.3-3.5; Hillier & Lieberman simplex problems
(tableau form and the Big-M variant). Use `print_tableau` to check each iteration.

## AI corner
Ask an LLM to *"perform one simplex pivot on this tableau and explain the ratio test"*, paste the
tableau printed by `lab.py`, and compare its arithmetic with the next tableau `orlib` prints.
LLMs often make arithmetic slips in long tableau calculations — a good exercise in checking.

<details><summary>Answers</summary>

* E2.1: x = (7/3, 1, 1/3), z = 31/3 ≈ 10.333 (three iterations).
* E2.2: unbounded — after x1 enters, the x2 column has no positive entry.
* E2.3: x = (3, 1), z = 9.
* E2.4: Phase I ends with a positive artificial → infeasible.
* E2.5: Dantzig cycles (iteration limit reached); Bland reaches z = 1.25 at x = (1, 0, 1, 0).
</details>
