# Module 04 — Transportation and Assignment Models

## Learning objectives
* Formulate transportation, assignment and transshipment problems; balance unbalanced ones.
* Build starting solutions: northwest corner, least cost, Vogel's approximation (VAM).
* Optimise with the MODI (u-v) method and stepping-stone loops.
* Solve assignment problems with the Hungarian method.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 5 *Transportation Model and Its Variants* (5.1-5.4: definition, non-traditional models, transportation algorithm, assignment model) |
| Hillier & Lieberman | *The Transportation and Assignment Problems* |
| Winston | *Transportation, Assignment, and Transshipment Problems* |

## Key ideas
* m sources with supply `s_i`, n destinations with demand `d_j`, unit cost `c_ij`. Balanced
  problems have m+n−1 basic cells; add a **dummy** row/column (cost 0, or a penalty) otherwise.
* **Starting solutions:** NW corner ignores costs; least cost is greedy; VAM allocates where the
  *penalty* (difference between the two cheapest cells) is largest and is usually near-optimal.
* **MODI:** set `u_1 = 0`, solve `u_i + v_j = c_ij` on basic cells, compute
  `d_ij = c_ij − u_i − v_j` for non-basic cells. If all `d_ij ≥ 0` the plan is optimal; otherwise
  the most negative cell enters, and a **stepping-stone loop** (+/− alternating) decides who leaves.
* **Degeneracy:** fewer than m+n−1 positive cells — add zero-valued basic cells that keep the
  basis a spanning tree (`_complete_basis` does exactly this).
* **Assignment** is a transportation problem with all supplies/demands = 1. The **Hungarian
  method** (row/column reduction + covering lines; implemented here in its O(n³) potentials form)
  solves it efficiently. Maximisation: minimise `max(c) − c`.

## Lab (`lab.py`)
Cement shipped from 3 plants to 4 sites: NW corner ($1,180) → least cost ($1,080) → VAM ($1,020).
MODI starting from NW corner reaches the optimum ($1,020) in 3 iterations, printing the most
negative `d_ij` each time. Then 4 technicians are assigned to 4 jobs (15 hours, confirmed by SciPy).

## Exercises
**E4.1** Plants supply 60, 50, 50; customers demand 40, 55, 45; costs
`[[4,7,6],[5,3,8],[6,5,4]]`. Balance the problem and find the optimal plan. Which plant keeps spare capacity?

**E4.2** Costs `[[10,2,20,11],[12,7,9,20],[4,14,16,18]]`, supply 15, 25, 10, demand 5, 15, 15, 15.
Compare the NW-corner, VAM and optimal costs. Do two MODI iterations by hand.

**E4.3** Four sales reps × four regions, expected sales ($k)
`[[42,35,28,21],[30,38,20,25],[33,25,30,15],[24,29,16,27]]`. Maximise total sales.

**E4.4 Transshipment.** Plants P1 (150) and P2 (200) ship through warehouses W1, W2 to customers
C1 (120), C2 (110), C3 (120). Arc costs are in `exercises.py`, including a W1→W2 link. Minimise cost.

**E4.5 (books).** Taha Problem Sets 5.1-5.4; Hillier & Lieberman's assignment problems (with
"impossible" assignments — use a large cost M).

## AI corner
Ask an LLM to explain *why* the stepping-stone loop is unique for each entering cell (answer: the
basic cells form a spanning tree, and adding one edge to a tree creates exactly one cycle). Then
ask it for a counter-example where the basis is *not* a tree — and check it with `orlib`.

<details><summary>Answers</summary>

* E4.1: cost 515; P1 keeps 20 units of spare capacity (dummy column).
* E4.2: NW 520, VAM 475, optimum 435.
* E4.3: rep i → region i (diagonal), total sales 137.
* E4.4: cost 2,370: P1→W2 150, P2→W1 200, W1→W2 90, W1→C2 110, W2→C1 120, W2→C3 120.
</details>
