"""Module 03 lab - duality and sensitivity analysis.
Run:  python modules/03_duality_sensitivity/lab.py
"""
import numpy as np
from scipy.optimize import linprog

from orlib.sensitivity import report
from orlib.simplex import simplex_max

c = np.array([30, 20])
A = np.array([[2, 1], [1, 1], [1, 0]])
b = np.array([100, 80, 40])

primal = simplex_max(c, A, b)
print("PRIMAL (workshop)\n" + report(primal, c, b, ["tables", "chairs"],
                                      ["carpentry", "finishing", "tbl_market"]))

# Dual: min b^T y  s.t. A^T y >= c, y >= 0
dual = linprog(b, A_ub=-A.T, b_ub=-c, method="highs")
print(f"\nDUAL: y = {dual.x}, w = {dual.fun}")
print("Strong duality: z* == w* ->", np.isclose(primal.objective, dual.fun))
print("Complementary slackness  y_i * slack_i:", dual.x * (b - A @ primal.x))

# What-if: one more finishing hour is worth the shadow price - verify by re-solving
b2 = b + np.array([0, 1, 0])
print(f"\nRe-solve with finishing = 81: z = {simplex_max(c, A, b2).objective} "
      f"(increase = {simplex_max(c, A, b2).objective - primal.objective})")
