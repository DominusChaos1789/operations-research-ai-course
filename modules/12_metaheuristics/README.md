# Module 12 — Heuristics and Metaheuristics (AI Search)

## Learning objectives
* Explain why exact methods break down on NP-hard problems such as the TSP.
* Build constructive heuristics (nearest neighbour) and local search (2-opt).
* Implement and tune three metaheuristics: simulated annealing, tabu search, genetic algorithms.
* Compare methods fairly: same instance, several seeds, quality *and* run time.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 10 *Heuristic Programming* (greedy heuristics, tabu, simulated annealing, genetic algorithm); Ch. 11 *Traveling Salesperson Problem* |
| Hillier & Lieberman | *Metaheuristics* |
| Talbi | *Metaheuristics*, Ch. 2 (single-solution) and Ch. 3 (population-based) |
| Russell & Norvig | *Artificial Intelligence: A Modern Approach*, ch. on local search (the AI view of the same ideas) |

## Key ideas
* **Exact enumeration** of an n-city TSP checks (n−1)!/2 tours — 39!/2 ≈ 10^46 for 40 cities.
* **Local search** moves to a better neighbour until none exists → a *local* optimum.
  2-opt neighbourhood: remove two edges, reconnect by reversing a segment.
* **Simulated annealing:** accept a worse move with probability `exp(−Δ/T)`; cool `T ← αT`.
  Slow cooling (α close to 1) explores more and usually ends better.
* **Tabu search:** always take the best non-tabu move (even if worse); forbid reversing recent
  moves for `tenure` iterations; *aspiration* lets a tabu move through if it beats the best.
* **Genetic algorithm:** a population evolves by selection (tournament), crossover (order
  crossover keeps tours valid) and mutation (inversion); elitism preserves the best.
* No free lunch: tuning matters more than the choice of metaheuristic. Always report several seeds.

## Lab (`lab.py`)
8 cities: compare heuristics with the brute-force optimum. 40 cities: nearest neighbour, 2-opt,
SA, tabu and GA side by side (length and seconds), plus plots of the best tour and the GA
convergence curve in `figures/`.

## Exercises
**E12.1** Study the cooling rate α ∈ {0.95, 0.99, 0.999, 0.9995} for SA on a 30-city instance (5 seeds each).
**E12.2** Multi-start local search: 20 random starts + 2-opt. How does it compare with SA?
**E12.3** Adapt SA to the 0/1 knapsack of E7.2 using a penalty for overweight; compare with the DP optimum.
**E12.4** Implement Or-opt (move a segment of 1-3 cities elsewhere) and add it to the local search.
**E12.5 (books).** Taha's heuristic-programming problem sets (apply tabu/SA/GA to the given small
instances by hand for a few iterations, then with `orlib`).

## AI corner
Ask an LLM to propose a *new* neighbourhood or crossover operator for the TSP, implement it, and
benchmark it against 2-opt on 5 seeds. LLMs are good idea generators; the benchmark decides.

<details><summary>Answers</summary>

* E12.1: mean tour length falls as α → 1 (≈ 505 → 476 on the reference instance); best ≈ 474.5.
* E12.2: best of 20 restarts ≈ 474.5 — on this instance multi-start 2-opt matches slow SA.
* E12.3: SA finds 44 (items 1, 4, 5, 6), the DP optimum.
* E12.4: open-ended — expect a 1-3% improvement over 2-opt alone.
</details>
