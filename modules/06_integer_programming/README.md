# Module 06 — Integer Programming

## Learning objectives
* Recognise when divisibility fails and integer or binary variables are needed.
* Model logic with binaries: either-or, if-then, fixed charges, set covering, k-out-of-n.
* Solve ILPs with LP-based branch and bound; understand bounding, fathoming and incumbents.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 9 *Integer Linear Programming* (9.1 illustrative applications, 9.2 algorithms: branch-and-bound and cutting planes) |
| Hillier & Lieberman | *Integer Programming* |
| Winston | *Integer Programming* |
| Williams | *Model Building...*, chapters on integer programming and logical conditions |

## Key ideas
* **Rounding the LP optimum is not enough:** it may be infeasible or far from optimal.
* **Branch and bound:** solve the LP relaxation; if a variable is fractional (e.g. x = 3.9),
  create two sub-problems x ≤ 3 and x ≥ 4. Fathom a node if it is infeasible, integer (new
  incumbent), or its LP bound is not better than the incumbent.
* **Binary modelling patterns** (y ∈ {0,1}, M a large constant):
  * fixed charge: `x <= M y`, objective `+ K y`
  * either-or: `g1(x) <= b1 + M y`, `g2(x) <= b2 + M(1 − y)`
  * if-then (x4 only if x3): `y4 <= y3`; mutual exclusion: `y1 + y2 <= 1`
  * set covering: each element covered at least once.
* A tighter **big-M** gives a stronger LP relaxation and faster solves.

## Lab (`lab.py`)
1. Branch and bound on `max 5x1 + 4x2`, `x1 + x2 <= 5`, `10x1 + 6x2 <= 45`: the tree is printed
   node by node (LP bound 23.75, integer optimum 23 at (3, 2), 9 nodes).
2. Fixed-charge facility location across three cities with PuLP/CBC.

## Exercises
**E6.1** Solve by branch and bound (draw the tree): `max 3x1 + 2x2` s.t. `2x1 + 2x2 <= 9`,
`8x1 + 2x2 <= 17`, x ≥ 0 integer. Compare your tree with `res.log`.

**E6.2 Capital budgeting.** Six projects with NPV 16, 22, 12, 8, 11, 19 and cost 5, 7, 4, 3, 4, 6;
budget 14. Choose projects to maximise NPV.

**E6.3** Add: projects 1 and 2 are mutually exclusive; project 4 requires project 3; at least one
of projects 5 and 6 must be chosen. New optimum?

**E6.4 Either-or.** `max 6a + 5b` with a ≤ 5, b ≤ 6 and *either* `3a + 2b <= 18` *or*
`2a + 4b <= 16` must hold.

**E6.5 Set covering.** Six candidate fire-station sites cover districts:
1:{1,2}, 2:{1,2,3}, 3:{3,4}, 4:{4,5,6}, 5:{5,6}, 6:{2,6}. Minimise stations covering all districts.

**E6.6 (books).** Taha Problem Sets 9.1 (applications) and 9.2 (B&B); Winston's
fixed-charge and either-or problems.

## AI corner
Big-M constraints are easy to get subtly wrong. Ask an LLM to formulate E6.4 and check its
answer: is M large enough to deactivate the constraint, but not absurdly large?

<details><summary>Answers</summary>

* E6.1: x = (1, 3), z = 9 (7 nodes with depth-first search).
* E6.2: projects 1, 4, 6 → NPV 43.
* E6.3: projects 3, 5, 6 → NPV 42.
* E6.4: a = 2, b = 6, z = 42 (the first constraint is the one that holds).
* E6.5: 2 stations (sites 2 and 4).
</details>
