"""Module 05 - solutions to the exercises in README.md."""
import math

from orlib.networks import cpm, dijkstra, floyd_warshall, max_flow, normal_cdf, path_to, pert

print("E5.1 equipment replacement as a shortest path")
# Node t = start of year t (1..5). Arc t->k = buy new machine at t, keep until k.
# Cost = purchase 12 + maintenance (2, 3, 5, 8 for ages 1..4) - salvage (7, 6, 4, 2 by age).
maint, salvage = [2, 3, 5, 8], [7, 6, 4, 2]
g = {t: {} for t in range(1, 6)}
for t in range(1, 5):
    for k in range(t + 1, min(t + 4, 5) + 1):
        age = k - t
        g[t][k] = 12 + sum(maint[:age]) - salvage[age - 1]
dist, pred = dijkstra(g, 1)
print(f"  min cost = {dist[5]}, buy at the start of years {path_to(pred, 5)[:-1]}")

print("\nE5.2 all-pairs distances between 4 depots")
nodes = list("ABCD")
gr = {"A": {"B": 3, "D": 7}, "B": {"A": 8, "C": 2}, "C": {"A": 5, "D": 1}, "D": {"A": 2}}
d = floyd_warshall(nodes, gr)
for i in nodes:
    print("  ", i, [d[i][j] for j in nodes])

print("\nE5.3 max flow with node capacity (split node b into b_in -> b_out, cap 25)")
net = {"s": {"a": 30, "b_in": 25}, "a": {"b_in": 15, "c": 20}, "b_in": {"b_out": 25},
       "b_out": {"c": 10, "t": 30}, "c": {"t": 25}, "t": {}}
print("  max flow =", max_flow(net, "s", "t")[0])

print("\nE5.4 CPM with crashing question")
proj = {"A": (4, []), "B": (6, []), "C": (3, ["A"]), "D": (5, ["A"]), "E": (4, ["B", "C"]),
        "F": (6, ["D", "E"]), "G": (2, ["B"]), "H": (3, ["F", "G"])}
r = cpm(proj)
print(f"  length {r['length']}, critical {r['critical']}, total slack of G = {r['slack']['G']}")

print("\nE5.5 PERT probability")
est = {"A": ((2, 4, 6), []), "B": ((4, 6, 14), []), "C": ((2, 3, 4), ["A"]),
       "D": ((3, 5, 7), ["A"]), "E": ((3, 4, 5), ["B", "C"]), "F": ((4, 6, 8), ["D", "E"])}
_, mu, var = pert(est)
print(f"  mean {mu:.3f}, var {var:.3f}, P(T <= 20) = {normal_cdf((20 - mu) / math.sqrt(var)):.3f}")
