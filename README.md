# Operations Research with Python and AI

A hands-on course in **Operations Research (OR)** that follows the classic textbooks
(Taha, Hillier & Lieberman, Winston) and connects them to modern **AI**:
metaheuristics, machine learning, reinforcement learning and large language models.

Every algorithm is implemented from scratch in readable Python (`orlib/`), checked against
production solvers (SciPy/HiGHS, PuLP/CBC, NetworkX), and practised through labs and
exercises with worked solutions.

```
operations-research-ai-course/
├── orlib/                 # teaching library: simplex, MODI, Hungarian, B&B, DP, queues, GA, RL, LLM...
├── modules/
│   ├── 01_lp_modeling/    # README.md (theory + readings + exercises) · lab.py · exercises.py
│   ├── 02_simplex/
│   └── ...                # 14 modules in total
├── projects/capstone.md   # final project
├── docs/study_with_ai.md  # how to use an LLM as an OR tutor (and its pitfalls)
└── tests/                 # pytest: algorithms vs solvers + every script runs
```

## Syllabus

| # | Module | Core techniques | AI connection | Taha (10th ed.) |
|---|--------|-----------------|---------------|-----------------|
| 01 | [LP modelling & graphical method](modules/01_lp_modeling) | formulation, corner points, PuLP | | Ch. 1-2 |
| 02 | [Simplex method](modules/02_simplex) | tableau, two-phase, degeneracy, Bland | | Ch. 3 |
| 03 | [Duality & sensitivity](modules/03_duality_sensitivity) | dual, shadow prices, ranging | | Ch. 3-4 |
| 04 | [Transportation & assignment](modules/04_transportation_assignment) | NW corner, VAM, MODI, Hungarian | | Ch. 5 |
| 05 | [Network models](modules/05_networks) | Dijkstra, Floyd, MST, max flow, CPM/PERT | | Ch. 6 |
| 06 | [Integer programming](modules/06_integer_programming) | branch & bound, binaries, big-M | | Ch. 9 |
| 07 | [Dynamic programming](modules/07_dynamic_programming) | Bellman recursion, knapsack, lot sizing, MDPs | foundation of RL | Ch. 12 |
| 08 | [Inventory models](modules/08_inventory) | EOQ, backorders, discounts, newsvendor | | Ch. 13, 16 |
| 09 | [Queueing & simulation](modules/09_queueing_simulation) | M/M/1, M/M/c, M/M/1/K, discrete-event sim | | Ch. 18-19 |
| 10 | [Decision analysis & games](modules/10_decision_games) | criteria, EVPI/EVSI, Bayes, zero-sum games | | Ch. 15 |
| 11 | [Markov chains](modules/11_markov_chains) | n-step, steady state, absorbing chains | | Ch. 17 |
| 12 | [Metaheuristics](modules/12_metaheuristics) | 2-opt, simulated annealing, tabu, genetic algorithms | AI search | Ch. 10-11 |
| 13 | [ML & RL for OR](modules/13_ml_rl_for_or) | predict-then-optimise, Q-learning | machine learning | (Powell; Sutton & Barto) |
| 14 | [LLMs as modelling assistants](modules/14_llm_modeling_assistant) | text → MILP → solver → report | Claude (Anthropic API) | |
| ★ | [Capstone project](projects/capstone.md) | end-to-end case study | all of the above | |

Suggested pace: one module per week (≈ 4 h reading + 3 h lab + 3 h exercises).

## Bibliography

Primary textbook

* **Hamdy A. Taha — *Operations Research: An Introduction*** (Pearson, 10th ed. 2017; 11th global ed. 2022).
  Chapter numbers in this course refer to the 10th edition; check your edition's table of contents.

Companion textbooks (chapters are cited by title because numbering changes between editions)

* **Frederick S. Hillier & Gerald J. Lieberman — *Introduction to Operations Research*** (McGraw-Hill, 11th ed.).
* **Wayne L. Winston — *Operations Research: Applications and Algorithms*** (Cengage, 4th ed.).
* Ronald L. Rardin — *Optimization in Operations Research* (Pearson, 2nd ed.).
* H. Paul Williams — *Model Building in Mathematical Programming* (Wiley, 5th ed.) — the best book on formulation.
* Dimitris Bertsimas & John N. Tsitsiklis — *Introduction to Linear Optimization* (Athena Scientific) — theory.
* Donald Gross, John Shortle, James Thompson & Carl Harris — *Fundamentals of Queueing Theory* (Wiley).
* El-Ghazali Talbi — *Metaheuristics: From Design to Implementation* (Wiley).
* Warren B. Powell — *Reinforcement Learning and Stochastic Optimization* (Wiley, 2022).
* Richard S. Sutton & Andrew G. Barto — *Reinforcement Learning: An Introduction* (MIT Press, 2nd ed., free online).

> **About the exercises.** The exercises in this repository are original problems written *in the
> style of* the end-of-chapter problem sets of these books, so they can be shared freely.
> Each module's README lists the matching sections of the books: solve those problem sets too,
> and use the `orlib` functions to check your hand calculations.

## Setup

```bash
git clone https://github.com/DominusChaos1789/operations-research-ai-course.git
cd operations-research-ai-course
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
pytest                       # ~1 minute: all algorithms and scripts should pass
python modules/01_lp_modeling/lab.py
```

Figures are written to `./figures/`. Python 3.10+ is required. The course pins `pulp<4`
because PuLP 4 replaced the classic `LpVariable(..., lowBound=...)` API used in most textbooks
and tutorials.

Module 14 (and the `--live` options) call Claude through the Anthropic API. Sign in once with
`ant auth login` (or set `ANTHROPIC_API_KEY`); everything else in the course runs offline.

## How each module works

1. **Read** the module README (key ideas + book sections).
2. **Run** `lab.py` and read it line by line — every number printed is explained in the README.
3. **Solve** the exercises on paper first, then with code; compare with `exercises.py`
   and the collapsed answers at the end of each README.
4. **Explore** the "AI corner" of the README: prompts for using an LLM as a tutor and
   critic, with the checks you must do on its answers.

## Why OR + AI?

Optimisation and AI are converging:

* **Metaheuristics** (module 12) are classic AI search methods applied to hard combinatorial problems.
* **Dynamic programming** (module 07) is the mathematical core of **reinforcement learning** (module 13).
* **Machine-learning forecasts** feed optimisation models (predict-then-optimise, module 13).
* **Large language models** can translate a manager's words into a formal model — but a
  certified solver must still compute the answer, and a human must still verify the model (module 14).

## License

Code and text: MIT (see [LICENSE](LICENSE)). Book titles are cited for reference only;
no copyrighted textbook content is reproduced.
