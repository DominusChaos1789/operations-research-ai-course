"""Module 04 - solutions to the exercises in README.md."""
import numpy as np
import pulp

from orlib.transportation import hungarian, modi, northwest_corner, vogel

print("E4.1 unbalanced problem (supply 160 > demand 140)")
cost = np.array([[4, 7, 6], [5, 3, 8], [6, 5, 4]])
supply, demand = [60, 50, 50], [40, 55, 45]
X, z, _ = modi(cost, supply, demand)
print(f"  cost = {z}; plan (last column = dummy / unused capacity):\n{X}")

print("\nE4.2 NW corner vs VAM vs optimum")
cost = np.array([[10, 2, 20, 11], [12, 7, 9, 20], [4, 14, 16, 18]])
supply, demand = [15, 25, 10], [5, 15, 15, 15]
print("  NW:", np.sum(northwest_corner(supply, demand)[0] * cost),
      " VAM:", np.sum(vogel(cost, supply, demand)[0] * cost),
      " optimum:", modi(cost, supply, demand)[1])

print("\nE4.3 maximisation assignment (sales $k of rep i in region j)")
sales = np.array([[42, 35, 28, 21], [30, 38, 20, 25], [33, 25, 30, 15], [24, 29, 16, 27]])
assign, _ = hungarian(sales.max() - sales)          # max -> min by 'regret' transformation
print("  assignment:", assign, " total sales =", sum(sales[i, j] for i, j in enumerate(assign)))

print("\nE4.4 transshipment through two warehouses (PuLP)")
arcs = {("P1", "W1"): 3, ("P1", "W2"): 4, ("P2", "W1"): 2, ("P2", "W2"): 5,
        ("W1", "C1"): 6, ("W1", "C2"): 4, ("W1", "C3"): 7,
        ("W2", "C1"): 3, ("W2", "C2"): 5, ("W2", "C3"): 4, ("W1", "W2"): 1}
net = {"P1": 150, "P2": 200, "W1": 0, "W2": 0, "C1": -120, "C2": -110, "C3": -120}
p = pulp.LpProblem("transship", pulp.LpMinimize)
f = {a: pulp.LpVariable(f"f_{a[0]}_{a[1]}", lowBound=0) for a in arcs}
p += pulp.lpSum(arcs[a] * f[a] for a in arcs)
for n, s in net.items():
    p += (pulp.lpSum(f[a] for a in arcs if a[0] == n) - pulp.lpSum(f[a] for a in arcs if a[1] == n) == s)
p.solve(pulp.PULP_CBC_CMD(msg=False))
print(f"  cost = {pulp.value(p.objective)}",
      {f"{a[0]}->{a[1]}": v.value() for a, v in f.items() if v.value() > 1e-9})
