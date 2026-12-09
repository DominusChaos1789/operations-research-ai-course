"""Machine learning meets OR.

1. Predict-then-optimise: forecast demand with a regression model, then feed the
   forecast (and its error distribution) into an inventory decision.
2. Reinforcement learning: tabular Q-learning on an inventory MDP, compared with the
   exact value-iteration policy from dynamic programming (Powell, "Reinforcement Learning
   and Stochastic Optimization"; Sutton & Barto, "Reinforcement Learning: An Introduction").
"""
from __future__ import annotations

import numpy as np


# ---------------------------------------------------------------- predict-then-optimise
def fit_linear_regression(X, y):
    """Ordinary least squares with intercept. Returns coefficient vector [b0, b1, ...]."""
    X = np.column_stack([np.ones(len(X)), np.asarray(X, float)])
    beta, *_ = np.linalg.lstsq(X, np.asarray(y, float), rcond=None)
    return beta


def predict(beta, X):
    X = np.column_stack([np.ones(len(X)), np.asarray(X, float)])
    return X @ beta


def make_demand_data(n_days: int = 365, seed: int = 0):
    """Synthetic daily demand driven by temperature, weekend and promotion features."""
    rng = np.random.default_rng(seed)
    day = np.arange(n_days)
    temp = 20 + 8 * np.sin(2 * np.pi * day / 365) + rng.normal(0, 2, n_days)
    weekend = (day % 7 >= 5).astype(float)
    promo = (rng.random(n_days) < 0.15).astype(float)
    demand = 50 + 3.0 * temp + 25 * weekend + 40 * promo + rng.normal(0, 10, n_days)
    X = np.column_stack([temp, weekend, promo])
    return X, np.maximum(demand, 0)


# ---------------------------------------------------------------- inventory MDP
class InventoryMDP:
    """Periodic-review inventory with stochastic demand.

    state  s = stock on hand (0..max_stock); action a = units ordered (arrive immediately);
    reward = price*sales - order_cost*a - fixed*(a>0) - hold*leftover - lost*unmet.
    """

    def __init__(self, max_stock=10, demand_probs=None, price=8.0, order_cost=3.0,
                 fixed=4.0, hold=0.5, lost=2.0):
        self.S = max_stock
        self.demand_probs = np.asarray(demand_probs if demand_probs is not None
                                       else [0.1, 0.2, 0.3, 0.2, 0.15, 0.05])
        self.price, self.c, self.K, self.h, self.p = price, order_cost, fixed, hold, lost

    def n_states(self):
        return self.S + 1

    def outcome(self, s, a, d):
        stock = min(s + a, self.S)
        sold = min(stock, d)
        nxt = stock - sold
        r = (self.price * sold - self.c * a - self.K * (a > 0)
             - self.h * nxt - self.p * (d - sold))
        return nxt, r

    def model(self):
        """Exact (P, R) arrays for value iteration: P[a, s, s'], R[a, s]."""
        n = self.n_states()
        P, R = np.zeros((n, n, n)), np.zeros((n, n))
        for a in range(n):
            for s in range(n):
                if s + a > self.S:                       # infeasible: heavy penalty
                    P[a, s, s] = 1; R[a, s] = -1e6; continue
                for d, pd in enumerate(self.demand_probs):
                    nxt, r = self.outcome(s, a, d)
                    P[a, s, nxt] += pd; R[a, s] += pd * r
        return P, R

    def step(self, s, a, rng):
        d = rng.choice(len(self.demand_probs), p=self.demand_probs)
        return self.outcome(s, a, d)


def q_learning(env: InventoryMDP, episodes=3000, horizon=50, gamma=0.95, alpha=0.1,
               eps_start=1.0, eps_end=0.05, seed=0):
    """Tabular Q-learning with epsilon-greedy exploration (model-free)."""
    rng = np.random.default_rng(seed)
    n = env.n_states()
    Q = np.zeros((n, n))
    for ep in range(episodes):
        eps = eps_end + (eps_start - eps_end) * np.exp(-5 * ep / episodes)
        s = int(rng.integers(n))
        for _ in range(horizon):
            feasible = np.arange(0, env.S - s + 1)
            if rng.random() < eps:
                a = int(rng.choice(feasible))
            else:
                a = int(feasible[np.argmax(Q[s, feasible])])
            s2, r = env.step(s, a, rng)
            best_next = Q[s2, : env.S - s2 + 1].max()
            Q[s, a] += alpha * (r + gamma * best_next - Q[s, a])
            s = s2
    policy = np.array([int(np.argmax(Q[s, : env.S - s + 1])) for s in range(n)])
    return Q, policy


def evaluate_policy(env: InventoryMDP, policy, gamma=0.95):
    """Exact discounted value of a deterministic policy (solves the Bellman linear system)."""
    P, R = env.model()
    n = env.n_states()
    Pp = np.array([P[policy[s], s] for s in range(n)])
    Rp = np.array([R[policy[s], s] for s in range(n)])
    return np.linalg.solve(np.eye(n) - gamma * Pp, Rp)
