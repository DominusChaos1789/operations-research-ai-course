"""Module 13 lab - machine learning and reinforcement learning for OR.
Run:  python modules/13_ml_rl_for_or/lab.py
"""
import numpy as np

from orlib.dynamic import value_iteration
from orlib.inventory import newsvendor_empirical
from orlib.learning import (InventoryMDP, evaluate_policy, fit_linear_regression,
                            make_demand_data, predict, q_learning)

print("A. Predict-then-optimise: demand forecast -> newsvendor order quantity")
X, y = make_demand_data(365, seed=0)
train, test = slice(0, 300), slice(300, 365)
beta = fit_linear_regression(X[train], y[train])
resid = y[train] - predict(beta, X[train])
print("  fitted coefficients [b0, temp, weekend, promo] =", beta.round(2))
price, cost, salvage = 6.0, 2.5, 0.5
profit = {"naive (mean demand)": 0.0, "ML forecast + residual quantile": 0.0, "perfect foresight": 0.0}
for xi, demand in zip(X[test], y[test]):
    f = predict(beta, xi[None, :])[0]
    q_ml = newsvendor_empirical(f + resid, price, cost, salvage)["Q"]
    q_naive = newsvendor_empirical(y[train], price, cost, salvage)["Q"]
    for name, q in [("naive (mean demand)", q_naive), ("ML forecast + residual quantile", q_ml),
                    ("perfect foresight", demand)]:
        sold = min(q, demand)
        profit[name] += price * sold - cost * q + salvage * (q - sold)
for k, v in profit.items():
    print(f"  {k:<33} profit over 65 test days = ${v:,.0f}")

print("\nB. Reinforcement learning vs dynamic programming on an inventory MDP")
env = InventoryMDP()
P, R = env.model()
V_dp, pol_dp = value_iteration(P, R, gamma=0.95)
Q, pol_rl = q_learning(env, episodes=4000, seed=0)
V_rl = evaluate_policy(env, pol_rl)
print("  DP optimal order per stock level:", pol_dp)
print("  Q-learning policy               :", pol_rl)
print(f"  value of policies from stock 0: DP {V_dp[0]:.2f} | Q-learning {V_rl[0]:.2f} "
      f"({100 * V_rl[0] / V_dp[0]:.1f}% of optimal)")
print("  Note the (s, S) structure: order up to a target level when stock is low.")
print("  stock + order (DP):", np.arange(len(pol_dp)) + pol_dp)
