"""Module 13 - solutions to the exercises in README.md."""
import numpy as np

from orlib.dynamic import value_iteration
from orlib.learning import InventoryMDP, evaluate_policy, fit_linear_regression, make_demand_data, predict, q_learning

print("E13.1 forecast accuracy: regression vs moving average (MAE on the last 65 days)")
X, y = make_demand_data(365, seed=0)
beta = fit_linear_regression(X[:300], y[:300])
mae_reg = np.mean(np.abs(predict(beta, X[300:]) - y[300:]))
ma = np.array([y[t - 7:t].mean() for t in range(300, 365)])
print(f"   regression MAE = {mae_reg:.2f}, 7-day moving average MAE = {np.mean(np.abs(ma - y[300:])):.2f}")

print("\nE13.2 learning curve: Q-learning episodes vs % of optimal value")
env = InventoryMDP()
P, R = env.model()
V_dp, _ = value_iteration(P, R, gamma=0.95)
for ep in (200, 1000, 4000):
    _, pol = q_learning(env, episodes=ep, seed=1)
    print(f"   {ep:5d} episodes: {100 * evaluate_policy(env, pol)[0] / V_dp[0]:6.2f}%")

print("\nE13.3 higher fixed ordering cost -> fewer, larger orders")
for K in (0.0, 4.0, 15.0):
    e = InventoryMDP(fixed=K)
    P, R = e.model()
    _, pol = value_iteration(P, R, gamma=0.95)
    print(f"   K = {K:4}: order policy {pol}")
