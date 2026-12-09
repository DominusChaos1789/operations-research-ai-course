# Module 07 — Dynamic Programming

## Learning objectives
* Decompose a problem into stages, states, decisions and a recursive return function.
* Solve allocation, knapsack, stage-network and lot-sizing problems with backward recursion.
* Extend DP to uncertainty: Markov decision processes (MDPs) and value iteration — the
  mathematical foundation of reinforcement learning (Module 13).

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 12 *Deterministic Dynamic Programming* (recursive nature, forward/backward recursion, applications: knapsack, workforce, equipment replacement, investment, inventory) |
| Hillier & Lieberman | *Dynamic Programming*; *Markov Decision Processes* |
| Winston | *Deterministic Dynamic Programming*; *Probabilistic Dynamic Programming*; *Markov Decision Processes* |
| Sutton & Barto | Ch. 3-4 (finite MDPs, dynamic programming) |

## Key ideas
* **Principle of optimality (Bellman):** whatever the first decision, the remaining decisions must
  be optimal for the state that results.
* Backward recursion: `f_k(s) = max_x { r_k(s, x) + f_{k+1}(s − x) }`, with `f_{K+1} = 0`.
* **Knapsack** state = remaining capacity; **allocation** state = units left; **Wagner-Whitin**
  lot sizing: produce in period j for periods j..t (an optimal plan never produces when stock > 0).
* **MDP:** `V(s) = max_a { R(s,a) + γ Σ_s' P(s'|s,a) V(s') }`. **Value iteration** repeats this
  update until convergence; the greedy action is the optimal policy.
* Curse of dimensionality: the table grows exponentially with the state description — the
  motivation for approximate DP and RL.

## Lab (`lab.py`)
Cargo loading (knapsack), allocating salespeople to regions, a 6-period lot-sizing plan, and a
machine-maintenance MDP (keep/repair) solved by value iteration.

## Exercises
**E7.1 Stagecoach.** Find the cheapest route A → E in the stage network in `exercises.py` with a
hand-written backward recursion; compare with Dijkstra.

**E7.2 Knapsack.** Values 12, 10, 8, 11, 14, 7, 9; weights 4, 6, 5, 7, 3, 1, 6; capacity 15.

**E7.3 Allocation.** 4 medical teams for 3 countries; gains (thousand life-years) for 0-4 teams:
A [0,45,70,90,105], B [0,20,45,75,110], C [0,50,70,80,100].

**E7.4 Lot sizing.** Demand 20, 30, 40; setup $50; holding $2/unit/period. Optimal plan?

**E7.5 Gambler's MDP.** You have $1-3 and want to reach $4; each bet of $1 or $2 is won with
probability 0.4. Which policy maximises the probability of reaching $4? Is bold play better?

**E7.6 (books).** Taha Problem Sets in Ch. 12 (knapsack, workforce size, equipment replacement);
Winston's probabilistic DP problems.

## AI corner
Ask an LLM to state the stages, states, decisions and recursion for a problem from the book
*before* writing code. Checking a DP formulation is easier than checking a numeric answer.

<details><summary>Answers</summary>

* E7.1: minimum cost 11: A → B3 → C2 → D2 → E.
* E7.2: value 44 with items 1, 4, 5, 6 (1-based).
* E7.3: 140 thousand life-years: A gets 1 team, B 2, C 1.
* E7.4: produce in every period (20, 30, 40), cost $150 — holding is too expensive to batch.
* E7.5: P(reach $4) = 0.16, 0.40, 0.64 from $1, $2, $3; bet $2 (bold) at $2. With p < 1/2 bold play is optimal.
</details>
