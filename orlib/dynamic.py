"""Dynamic programming (Taha Ch. 12; Hillier & Lieberman "Dynamic Programming";
Winston "Deterministic / Probabilistic Dynamic Programming").

Bellman's principle: an optimal policy has optimal sub-policies. Every function below
fills a table stage by stage, then recovers the decisions by walking it backwards.
"""
from __future__ import annotations

import numpy as np


def knapsack_01(values, weights, capacity: int):
    """0/1 knapsack. Returns (best_value, chosen_item_indices)."""
    n = len(values)
    f = np.zeros((n + 1, capacity + 1))
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for cap in range(capacity + 1):
            f[i, cap] = f[i - 1, cap]
            if w <= cap:
                f[i, cap] = max(f[i, cap], f[i - 1, cap - w] + v)
    chosen, cap = [], capacity
    for i in range(n, 0, -1):
        if f[i, cap] != f[i - 1, cap]:
            chosen.append(i - 1); cap -= weights[i - 1]
    return float(f[n, capacity]), chosen[::-1]


def resource_allocation(returns: list[list[float]], units: int):
    """Allocate `units` indivisible units among activities.

    returns[k][x] = return of giving x units to activity k (x = 0..units).
    Returns (best_total, allocation_per_activity).
    """
    K = len(returns)
    f = np.full((K + 1, units + 1), -np.inf)
    f[K, :] = 0.0
    choice = np.zeros((K, units + 1), dtype=int)
    for k in range(K - 1, -1, -1):                 # backward recursion
        for s in range(units + 1):                 # s = units still available
            for x in range(min(s, len(returns[k]) - 1) + 1):
                val = returns[k][x] + f[k + 1, s - x]
                if val > f[k, s]:
                    f[k, s], choice[k, s] = val, x
    alloc, s = [], units
    for k in range(K):
        alloc.append(int(choice[k, s])); s -= choice[k, s]
    return float(f[0, units]), alloc


def production_planning(demand, setup_cost, hold_cost, unit_cost=0.0):
    """Wagner-Whitin uncapacitated lot sizing. Returns (min_cost, production_per_period)."""
    T = len(demand)
    f = [0.0] + [np.inf] * T                     # f[t] = cost of satisfying periods 0..t-1
    last = [0] * (T + 1)
    for t in range(1, T + 1):
        for j in range(1, t + 1):                # produce in period j for periods j..t
            hold = sum(hold_cost * (k - j) * demand[k - 1] for k in range(j, t + 1))
            cost = f[j - 1] + setup_cost + hold + unit_cost * sum(demand[j - 1:t])
            if cost < f[t]:
                f[t], last[t] = cost, j
    plan, t = [0.0] * T, T
    while t > 0:
        j = last[t]
        plan[j - 1] = float(sum(demand[j - 1:t])); t = j - 1
    return float(f[T]), plan


def value_iteration(P, R, gamma=0.95, tol=1e-9, max_iter=10_000):
    """Markov decision process by value iteration.

    P[a] is an |S|x|S| transition matrix for action a, R[a] the |S| expected reward vector.
    Returns (V, policy).
    """
    P, R = np.asarray(P, float), np.asarray(R, float)
    V = np.zeros(P.shape[1])
    for _ in range(max_iter):
        Q = R + gamma * P @ V                       # shape (A, S)
        V_new = Q.max(axis=0)
        if np.max(np.abs(V_new - V)) < tol:
            V = V_new
            break
        V = V_new
    Q = R + gamma * P @ V
    return V, Q.argmax(axis=0)
