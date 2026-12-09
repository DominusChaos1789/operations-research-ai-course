"""Module 01 lab - modelling with linear programming and the graphical method.

Case: a furniture workshop makes tables (x1) and chairs (x2).
    max  z = 30 x1 + 20 x2              (profit, $)
    s.t. 2 x1 +   x2 <= 100             carpentry hours
           x1 +   x2 <=  80             finishing hours
           x1         <=  40             market limit for tables
           x1, x2 >= 0
Run:  python modules/01_lp_modeling/lab.py
"""
import numpy as np
import pulp
from scipy.optimize import linprog

from orlib.plotting import plot_lp_2d

c = [30, 20]
A = [[2, 1], [1, 1], [1, 0]]
b = [100, 80, 40]
labels = ["carpentry", "finishing", "table market"]

# 1) Graphical method: enumerate corner points of the feasible region ----------------
print("Corner-point enumeration (the graphical method in code)")
lines = [(np.array(a, float), bi) for a, bi in zip(A, b)] + [(np.array([1.0, 0]), 0), (np.array([0, 1.0]), 0)]
corners = []
for i in range(len(lines)):
    for j in range(i + 1, len(lines)):
        M = np.vstack([lines[i][0], lines[j][0]])
        if abs(np.linalg.det(M)) < 1e-12:
            continue
        p = np.linalg.solve(M, [lines[i][1], lines[j][1]])
        if np.all(p >= -1e-9) and np.all(np.array(A) @ p <= np.array(b) + 1e-9):
            corners.append(p)
for p in corners:
    print(f"  corner {np.round(p, 2)}  z = {np.dot(c, p):.1f}")
best = max(corners, key=lambda p: np.dot(c, p))
print(f"Best corner: {best}, z = {np.dot(c, best):.1f}")
print("Figure saved to", plot_lp_2d(A, b, c, optimum=best, labels=labels, filename="m01_workshop.png"))

# 2) SciPy (HiGHS) - note linprog minimises, so we negate c ------------------------
res = linprog(-np.array(c), A_ub=A, b_ub=b, method="highs")
print(f"\nSciPy:  x = {res.x}, z = {-res.fun:.1f}")
print("  shadow prices (dual values):", -res.ineqlin.marginals)

# 3) PuLP - the algebraic modelling style you will use for bigger models ------------
prob = pulp.LpProblem("workshop", pulp.LpMaximize)
x1 = pulp.LpVariable("tables", lowBound=0)
x2 = pulp.LpVariable("chairs", lowBound=0)
prob += 30 * x1 + 20 * x2, "profit"
prob += 2 * x1 + x2 <= 100, "carpentry"
prob += x1 + x2 <= 80, "finishing"
prob += x1 <= 40, "table_market"
prob.solve(pulp.PULP_CBC_CMD(msg=False))
print(f"\nPuLP:   tables = {x1.value()}, chairs = {x2.value()}, profit = {pulp.value(prob.objective)}")
for name, con in prob.constraints.items():
    print(f"  {name:<13} slack = {con.slack:6.2f}  shadow price = {con.pi}")
