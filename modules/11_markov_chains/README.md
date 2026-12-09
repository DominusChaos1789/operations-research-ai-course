# Module 11 — Markov Chains

## Learning objectives
* Build transition matrices; compute n-step probabilities and state distributions.
* Compute steady-state probabilities, mean first-passage and recurrence times.
* Analyse absorbing chains: expected time to absorption and absorption probabilities.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 17 *Markov Chains* (definition, absolute and n-step probabilities, classification of states, steady state, first passage time, absorbing states) |
| Hillier & Lieberman | *Markov Chains* |
| Winston | *Markov Chains* |

## Key ideas
* `P^(n) = P^n`; distribution after n steps: `a^(n) = a^(0) P^n`.
* An **ergodic** chain has a unique steady state: `π P = π`, `Σ π = 1`; mean recurrence time `1/π_j`.
* **Mean first passage** `m_ij`: solve `m_ij = 1 + Σ_{k≠j} p_ik m_kj`.
* **Absorbing chains:** write `P = [[Q, R],[0, I]]`. The fundamental matrix `N = (I − Q)^-1`
  gives expected visits; `t = N·1` expected steps to absorption; `B = N R` absorption probabilities.

## Lab (`lab.py`)
Brand switching among three coffee brands (3-month shares, long-run shares, first-passage times)
and an accounts-receivable model that estimates bad debt.

## Exercises
**E11.1** Weather chain `[[0.6,0.3,0.1],[0.3,0.4,0.3],[0.2,0.4,0.4]]`: P(rain in 2 days | sunny today)? Steady state?
**E11.2** A machine moves between 4 condition states (matrix in `exercises.py`); state 4 triggers
replacement. Costs per period 0, 1000, 3000, 6000. Long-run expected cost per period?
**E11.3** Mean first-passage and recurrence times for E11.1.
**E11.4** Students: 1st year → (repeat 0.15, pass 0.75, drop 0.10); 2nd year → (repeat 0.10,
graduate 0.80, drop 0.10). P(graduate) for a new student and expected years enrolled?
**E11.5 (books).** Taha Problem Sets on steady state and absorbing chains; Winston's
accounts-receivable and brand-switching problems.

## AI corner
Ask an LLM to *classify* the states of a chain you design (transient, recurrent, periodic). It is a
good conceptual test, and `orlib` can verify the numbers.

<details><summary>Answers</summary>

* E11.1: 0.19; π = (0.393, 0.361, 0.246).
* E11.2: π = (0.154, 0.538, 0.154, 0.154), expected cost ≈ $1,923 per period.
* E11.3: recurrence times 2.54, 2.77, 4.07; e.g. sunny → rainy takes 6 days on average.
* E11.4: P(graduate) = 0.784, expected 2.157 years enrolled.
</details>
