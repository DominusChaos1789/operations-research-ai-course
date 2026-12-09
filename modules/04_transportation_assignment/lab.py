"""Module 04 lab - transportation and assignment models.
Run:  python modules/04_transportation_assignment/lab.py
"""
import numpy as np
from scipy.optimize import linear_sum_assignment

from orlib.transportation import hungarian, least_cost, modi, northwest_corner, vogel

# Three plants ship cement to four construction sites ($/ton)
cost = np.array([[8, 6, 10, 9],
                 [9, 12, 13, 7],
                 [14, 9, 16, 5]])
supply = [35, 50, 40]
demand = [45, 20, 30, 30]

print("Starting solutions (total cost):")
for name, (X, _) in {"Northwest corner": northwest_corner(supply, demand),
                     "Least cost": least_cost(cost, supply, demand),
                     "Vogel (VAM)": vogel(cost, supply, demand)}.items():
    print(f"  {name:<17} {np.sum(X * cost):8.1f}")

print("\nMODI (u-v) iterations starting from the northwest-corner solution:")
X0, basis0 = northwest_corner(supply, demand)
X, total, iters = modi(cost, supply, demand, X=X0, basis=basis0, verbose=True)
print(f"\nOptimal plan after {iters} MODI iterations, cost = {total}")
print("(Vogel's start was already optimal here - VAM is often within a few % of the optimum.)")
print(X)

print("\nAssignment: 4 technicians x 4 jobs (hours)")
hours = np.array([[14, 5, 8, 7],
                  [2, 12, 6, 5],
                  [7, 8, 3, 9],
                  [2, 4, 6, 10]])
assign, total = hungarian(hours)
print("  Hungarian:", {f"tech{i + 1}": f"job{j + 1}" for i, j in enumerate(assign)}, "hours =", total)
r, c = linear_sum_assignment(hours)
print("  SciPy check:", hours[r, c].sum())
