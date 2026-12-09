"""Module 07 lab - deterministic and stochastic dynamic programming.
Run:  python modules/07_dynamic_programming/lab.py
"""
import numpy as np

from orlib.dynamic import knapsack_01, production_planning, resource_allocation, value_iteration

print("A. Cargo loading (0/1 knapsack): values, weights, capacity 10")
print("  ", knapsack_01([10, 40, 30, 50], [5, 4, 6, 3], 10))

print("\nB. Allocating 5 salespeople to 3 regions (extra sales, $k)")
returns = [[0, 25, 42, 55, 63, 68],
           [0, 20, 38, 54, 65, 72],
           [0, 28, 45, 56, 61, 64]]
print("  ", resource_allocation(returns, 5))

print("\nC. Lot sizing (Wagner-Whitin): demand, setup 100, holding 1/unit/period")
print("  ", production_planning([60, 100, 140, 200, 120, 80], setup_cost=100, hold_cost=1))

print("\nD. Markov decision process: machine maintenance")
# states: 0 good, 1 worn, 2 broken | actions: 0 do nothing, 1 repair
P = np.array([[[0.7, 0.3, 0.0], [0.0, 0.6, 0.4], [0.0, 0.0, 1.0]],      # do nothing
              [[0.9, 0.1, 0.0], [0.9, 0.1, 0.0], [0.9, 0.1, 0.0]]])     # repair
R = np.array([[100, 60, -20],                                            # profit per period
              [80, 40, -60]])
V, policy = value_iteration(P, R, gamma=0.9)
print("   V =", V.round(2), " policy =", ["repair" if a else "keep" for a in policy])
