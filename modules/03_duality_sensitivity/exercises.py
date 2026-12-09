"""Module 03 - solutions to the exercises in README.md."""
import numpy as np
from scipy.optimize import linprog

from orlib.sensitivity import cost_ranging, report, rhs_ranging
from orlib.simplex import simplex_max

# Bakery: bread (x1), cakes (x2), pies (x3); profits per batch
c = np.array([12, 18, 15])
A = np.array([[2, 4, 3],      # oven hours
              [3, 2, 2],      # labour hours
              [1, 2, 1]])     # flour (sacks)
b = np.array([60, 50, 24])
r = simplex_max(c, A, b)
print("E3.1-E3.3 bakery\n" + report(r, c, b, ["bread", "cakes", "pies"], ["oven", "labour", "flour"]))

print("\nE3.1 dual problem")
d = linprog(b, A_ub=-A.T, b_ub=-c, method="highs")
print(f"  y = {d.x.round(4)}, w = {d.fun:.4f}")

print("\nE3.4 Worth renting 6 more oven hours at $2.50/hour?")
rng = rhs_ranging(r, b)[0]
gain = r.duals[0] * 6
print(f"  oven range {rng}; 66 inside range -> gain = {gain:.2f} vs cost 15.00 -> "
      f"{'rent' if gain > 15 else 'do not rent'}")
print(f"  check by re-solving: {simplex_max(c, A, b + [6, 0, 0]).objective - r.objective:.2f}")

print("\nE3.5 New product 'muffins': profit 14, uses 2 oven, 1 labour, 1 flour. Price it out:")
col = np.array([2, 1, 1])
reduced = r.duals @ col - 14
print(f"  reduced cost = y^T a - c = {reduced:.3f} -> {'profitable to add' if reduced < 0 else 'not worth producing'}")
r2 = simplex_max(np.append(c, 14), np.column_stack([A, col]), b)
print(f"  re-solved with muffins: z = {r2.objective:.3f}, x = {r2.x.round(3)}")

print("\nE3.2 cost ranges:", [str(x) for x in cost_ranging(r, c)])
