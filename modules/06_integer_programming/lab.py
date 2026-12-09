"""Module 06 lab - integer programming: branch and bound and classic MILP models.
Run:  python modules/06_integer_programming/lab.py
"""
import pulp

from orlib.integer import branch_and_bound

print("A. Branch and bound, printed node by node")
#   max 5x1 + 4x2  s.t.  x1 + x2 <= 5,  10x1 + 6x2 <= 45,  x integer >= 0
res = branch_and_bound([5, 4], [[1, 1], [10, 6]], [5, 45], verbose=True)
print(f"Optimum x = {res.x}, z = {res.objective}, nodes = {res.nodes_explored}")
print("(The LP relaxation gives z = 23.75 - rounding it would be infeasible or sub-optimal.)")

print("\nB. Fixed-charge facility location (binary open/close + continuous flows)")
plants = {"Lima": (400, 12_000), "Quito": (300, 9_000), "Bogota": (500, 15_000)}   # capacity, fixed cost
clients = {"c1": 120, "c2": 150, "c3": 100, "c4": 180}
ship = {("Lima", "c1"): 4, ("Lima", "c2"): 6, ("Lima", "c3"): 9, ("Lima", "c4"): 11,
        ("Quito", "c1"): 7, ("Quito", "c2"): 3, ("Quito", "c3"): 4, ("Quito", "c4"): 8,
        ("Bogota", "c1"): 10, ("Bogota", "c2"): 8, ("Bogota", "c3"): 3, ("Bogota", "c4"): 2}
m = pulp.LpProblem("facility_location", pulp.LpMinimize)
y = {p: pulp.LpVariable(f"open_{p}", cat="Binary") for p in plants}
x = {k: pulp.LpVariable(f"x_{k[0]}_{k[1]}", lowBound=0) for k in ship}
m += pulp.lpSum(plants[p][1] * y[p] for p in plants) + pulp.lpSum(ship[k] * 20 * x[k] for k in ship)
for cl, d in clients.items():
    m += pulp.lpSum(x[p, cl] for p in plants) == d
for p, (cap, _) in plants.items():
    m += pulp.lpSum(x[p, cl] for cl in clients) <= cap * y[p]      # big-M linking constraint
m.solve(pulp.PULP_CBC_CMD(msg=False))
print("  open:", [p for p in plants if y[p].value() > 0.5], " total cost:", pulp.value(m.objective))
