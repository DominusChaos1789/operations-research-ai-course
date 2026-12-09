"""Module 06 - solutions to the exercises in README.md."""
import pulp

from orlib.dynamic import knapsack_01
from orlib.integer import branch_and_bound


def solve(p):
    p.solve(pulp.PULP_CBC_CMD(msg=False))
    return pulp.value(p.objective)


print("E6.1 branch and bound by hand")
r = branch_and_bound([3, 2], [[2, 2], [8, 2]], [9, 17])
print(f"  x = {r.x}, z = {r.objective}, nodes = {r.nodes_explored}")
print("\n".join("   " + line for line in r.log))

print("\nE6.2 capital budgeting (binary knapsack)")
npv = [16, 22, 12, 8, 11, 19]
cost = [5, 7, 4, 3, 4, 6]
best, chosen = knapsack_01(npv, cost, 14)
print(f"  NPV = {best}, projects = {[c + 1 for c in chosen]}")

print("\nE6.3 logical constraints")
p = pulp.LpProblem("logic", pulp.LpMaximize)
x = [pulp.LpVariable(f"p{k + 1}", cat="Binary") for k in range(6)]
p += pulp.lpSum(v * xi for v, xi in zip(npv, x))
p += pulp.lpSum(c * xi for c, xi in zip(cost, x)) <= 14
p += x[0] + x[1] <= 1          # projects 1 and 2 are mutually exclusive
p += x[3] <= x[2]              # 4 only if 3
p += x[4] + x[5] >= 1          # at least one of 5, 6
print(f"  NPV = {solve(p)}, projects = {[k + 1 for k in range(6) if x[k].value() > 0.5]}")

print("\nE6.4 either-or (machine can run job A or job B setup, big-M = 100)")
p = pulp.LpProblem("either_or", pulp.LpMaximize)
a = pulp.LpVariable("a", lowBound=0); b = pulp.LpVariable("b", lowBound=0)
z = pulp.LpVariable("z", cat="Binary")
p += 6 * a + 5 * b
p += 3 * a + 2 * b <= 18 + 100 * z           # constraint 1 holds when z = 0
p += 2 * a + 4 * b <= 16 + 100 * (1 - z)     # constraint 2 holds when z = 1
p += a <= 5
p += b <= 6
print(f"  z = {solve(p)}, a = {a.value()}, b = {b.value()}, active set = {'2' if z.value() > 0.5 else '1'}")

print("\nE6.5 set covering: fire stations covering 6 districts")
covers = {1: [1, 2], 2: [1, 2, 3], 3: [3, 4], 4: [4, 5, 6], 5: [5, 6], 6: [2, 6]}
p = pulp.LpProblem("cover", pulp.LpMinimize)
s = {k: pulp.LpVariable(f"s{k}", cat="Binary") for k in covers}
p += pulp.lpSum(s.values())
for d in range(1, 7):
    p += pulp.lpSum(s[k] for k in covers if d in covers[k]) >= 1
print(f"  stations = {solve(p):.0f}: {[k for k in s if s[k].value() > 0.5]}")
