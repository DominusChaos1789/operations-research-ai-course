# Module 05 — Network Models

## Learning objectives
* Model problems as graphs: shortest route, minimum spanning tree, maximum flow, project networks.
* Implement Dijkstra, Floyd-Warshall, Kruskal and Edmonds-Karp; know when each applies.
* Schedule projects with CPM (earliest/latest times, slack, critical path) and PERT (probabilities).

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 6 *Network Model* (6.1-6.5: scope, minimal spanning tree, shortest route, maximal flow, CPM and PERT) |
| Hillier & Lieberman | *Network Optimization Models*; *Project Management with PERT/CPM* |
| Winston | *Network Models* |

## Key ideas
* **Shortest route:** Dijkstra (non-negative arcs, greedy label-setting); Floyd-Warshall
  (all pairs, handles negative arcs without negative cycles). Many problems hide a shortest
  route — e.g. **equipment replacement** (nodes = years, arcs = "buy at t, sell at k").
* **Minimum spanning tree:** Kruskal adds the cheapest edge that does not create a cycle.
* **Maximum flow:** augment along paths in the residual network; **max-flow = min-cut**. Node
  capacities are handled by splitting a node into in/out copies.
* **CPM:** forward pass (ES, EF), backward pass (LS, LF), total slack = LS − ES; zero-slack
  activities form the critical path.
* **PERT:** mean `(a + 4m + b)/6`, variance `((b − a)/6)^2`; project duration ≈ Normal on the
  critical path (central limit theorem — a known optimistic approximation).

## Lab (`lab.py`)
Dijkstra on a road network, Kruskal on a cable network, Edmonds-Karp on a pipeline, CPM on a
7-activity project (critical path A → C → F, 16 weeks) and the PERT probability of finishing in
18 weeks. All algorithms are cross-checked against NetworkX in `tests/`.

## Exercises
**E5.1 Equipment replacement.** A machine costs $12k. Maintenance in its 1st-4th year of age costs
2, 3, 5, 8 ($k); salvage value after 1-4 years is 7, 6, 4, 2. Plan purchases for a 4-year horizon
(years 1-4, nodes 1-5) with minimum net cost.

**E5.2** Find all-pairs shortest distances for the 4-depot network in `exercises.py` with Floyd-Warshall.

**E5.3** Maximum flow with a node capacity of 25 at node b (see network in `exercises.py`).

**E5.4** CPM for activities A(4), B(6), C(3|A), D(5|A), E(4|B,C), F(6|D,E), G(2|B), H(3|F,G).
Find the critical path and the slack of G.

**E5.5** PERT estimates (a, m, b): A(2,4,6), B(4,6,14), C(2,3,4|A), D(3,5,7|A), E(3,4,5|B,C),
F(4,6,8|D,E). Probability of finishing within 20 weeks?

**E5.6 (books).** Taha Problem Sets 6.2-6.5 (including the CPM/PERT sets); Winston's maximum-flow
and shortest-path applications.

## AI corner
Graph problems are a good place to see an LLM *reason* versus *compute*: ask it for the shortest
path in E5.2 and compare with Floyd-Warshall. Then ask it to write a NetworkX script instead —
code is verifiable, prose arithmetic is not.

<details><summary>Answers</summary>

* E5.1: net cost 22 ($k): buy at the start of years 1 and 3 (keep each machine 2 years).
* E5.2: rows A..D → A [0,3,5,6], B [5,0,2,3], C [3,6,0,1], D [2,5,7,0].
* E5.3: maximum flow = 45.
* E5.4: length 20, critical path A-C-E-F-H, slack(G) = 9.
* E5.5: two critical paths tie at mean 17 (A-C-E-F, variance 1.11; B-E-F, variance 3.33). Using the
  larger variance: P(T ≤ 20) = Φ(3/√3.333) ≈ 0.950. (Summing the variances of *all* critical
  activities, 3.89, is a common mistake.)
</details>
