# Module 10 — Decision Analysis and Game Theory

## Learning objectives
* Choose among alternatives under uncertainty (Laplace, maximin, maximax, Hurwicz, Savage).
* Use expected value, EVPI, Bayesian revision and EVSI under risk.
* Solve two-person zero-sum games: saddle points and mixed strategies by LP.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 15 *Decision Analysis and Games* (decision under certainty — AHP, under risk, under uncertainty, game theory) |
| Hillier & Lieberman | *Decision Analysis*; *Game Theory* |
| Winston | *Decision Making under Uncertainty*; *Game Theory* |

## Key ideas
* **Uncertainty (no probabilities):** Laplace (average), maximin (pessimist), maximax (optimist),
  Hurwicz `α·max + (1−α)·min`, Savage (minimise maximum regret). Different rules, different answers.
* **Risk (probabilities known):** maximise expected value. **EVPI** = E[best payoff per state] −
  max EV — an upper bound on what any information is worth.
* **Bayes:** posterior `P(state | signal) ∝ P(signal | state)·P(state)`.
  **EVSI** = E[best EV after seeing the signal] − max EV (prior). Efficiency = EVSI / EVPI.
* **Zero-sum games:** a saddle point exists when maximin = minimax. Otherwise the value and the
  optimal mixed strategies solve a pair of dual LPs (von Neumann's minimax theorem = LP duality).

## Lab (`lab.py`)
A restaurant chooses its size before knowing demand: all five criteria, EV and EVPI, the value of
a market study (EVSI), then a pure-strategy and a mixed-strategy game.

## Exercises
**E10.1** Farmer's payoffs (rows wheat, corn, soy; columns dry, normal, wet):
`[[20,40,30],[-10,60,80],[15,35,45]]`. Apply all five criteria (Hurwicz α = 0.3).
**E10.2** With probabilities 0.25/0.5/0.25, find the EV decision and EVPI.
**E10.3** A forecast says "dry" with probability 0.7, 0.2, 0.1 given dry, normal, wet. Compute
P("dry"), the posterior after "dry", and the EVSI.
**E10.4** Does `[[4,2,3],[1,0,6],[5,1,2]]` have a saddle point? Value?
**E10.5** Solve the game `[[2,-1,3],[-3,4,-2],[1,0,1]]` by LP.
**E10.6** Solve rock-paper-scissors.
**E10.7 (books).** Taha Problem Sets on decision trees and on games solved by LP; Winston's
decision-tree problems (draw the tree and check with `expected_value` / `evsi`).

## AI corner
LLMs are good at turning a messy decision story into a payoff table — and at forgetting a state
of nature. Ask one to build the table for a case from the book, then check every cell.

<details><summary>Answers</summary>

* E10.1: Laplace corn, maximin wheat, maximax corn, Hurwicz(0.3) wheat, Savage corn.
* E10.2: EV = (32.5, 47.5, 32.5) → corn; EVPI = 7.5.
* E10.3: P("dry") = 0.30; posterior (0.583, 0.333, 0.083); EVSI = 2.0.
* E10.4: yes — value 2 (row 1, column 2).
* E10.5: value 0.5; row (0.7, 0.3, 0); column (0.5, 0.5, 0).
* E10.6: value 0, each player mixes (1/3, 1/3, 1/3).
</details>
