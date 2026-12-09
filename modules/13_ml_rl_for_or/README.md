# Module 13 — Machine Learning and Reinforcement Learning for OR

## Learning objectives
* Combine a forecasting model with an optimisation model (predict-then-optimise).
* Use forecast *errors*, not only point forecasts, in stochastic decisions.
* Formulate a sequential decision problem as an MDP and solve it with Q-learning.
* Compare a model-free RL policy with the exact DP policy and explain the gap.

## Readings
| Book | Sections |
|------|----------|
| Taha (10th ed.) | Ch. 16 *Probabilistic Inventory Models* (single-period models); Ch. 12 (DP) as background |
| Hillier & Lieberman | *Markov Decision Processes* |
| Powell | *Reinforcement Learning and Stochastic Optimization*, Ch. 1-2 (modelling framework), Ch. 9 (sequential decision problems) |
| Sutton & Barto | Ch. 6 *Temporal-Difference Learning* (Q-learning) |

## Key ideas
* **Predict-then-optimise:** fit `demand ≈ f(features)`, then choose the order as the
  critical-ratio quantile of `forecast + residuals` (Module 08's newsvendor fed by data).
  Better forecasts → less over- and under-stocking → more profit.
* **MDP for inventory:** state = stock, action = order quantity, reward = sales − costs.
  DP (value iteration, Module 07) needs the transition model; **Q-learning** learns from
  simulated experience only:
  `Q(s,a) ← Q(s,a) + α [r + γ max_a' Q(s',a') − Q(s,a)]`.
* Exploration (ε-greedy) vs exploitation; learning curves; the (s, S) structure of optimal inventory policies.
* When you *have* a model, DP is exact and fast; RL shines when the model is unknown or the
  state space is too large for tables (then use function approximation / deep RL).

## Lab (`lab.py`)
A. 300 days of synthetic demand (temperature, weekends, promotions) train a regression; on 65 test
days the ML-based newsvendor earns ≈ $23.3k vs $21.1k for the naive rule (perfect foresight: $24.8k).
B. Q-learning on an inventory MDP reaches ≈ 97% of the value of the exact DP policy.

## Exercises
**E13.1** Compare the regression's MAE with a 7-day moving average on the test set.
**E13.2** Plot the learning curve: % of the optimal value after 200, 1,000 and 4,000 episodes.
**E13.3** Increase the fixed ordering cost K from 0 to 15. How does the optimal policy change? Relate to EOQ.
**E13.4** Replace the linear regression by a gradient-boosting model (scikit-learn) and measure the profit change.
**E13.5** Add a lead time of one period to the MDP (the state becomes (stock, pipeline)). Re-solve with DP and Q-learning.

## AI corner
Ask an LLM to write the Q-learning update for E13.5's extended state. Then test it: the
`evaluate_policy` function gives the exact value of whatever policy it learns.

<details><summary>Answers</summary>

* E13.1: regression MAE ≈ 8.9 vs moving average ≈ 20.8.
* E13.2: ≈ 86% (200 episodes), 98% (1,000), 99% (4,000).
* E13.3: K = 0 → order up to 4 every period (small frequent orders); K = 4 → order up to 7 when
  stock ≤ 2; K = 15 → order up to 10 only when stock ≤ 1 (larger, rarer orders — the same
  trade-off as Q* = sqrt(2KD/h)).
</details>
