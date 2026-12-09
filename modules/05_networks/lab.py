"""Module 05 lab - network models: shortest path, MST, maximum flow, CPM/PERT.
Run:  python modules/05_networks/lab.py
"""
import math

from orlib.networks import cpm, dijkstra, kruskal, max_flow, normal_cdf, path_to, pert

roads = {"1": {"2": 7, "3": 9, "6": 14}, "2": {"3": 10, "4": 15}, "3": {"4": 11, "6": 2},
         "4": {"5": 6}, "6": {"5": 9}, "5": {}}
dist, pred = dijkstra(roads, "1")
print("Shortest route 1 -> 5:", " -> ".join(path_to(pred, "5")), "length", dist["5"])

edges = [("A", "B", 1), ("A", "C", 5), ("A", "D", 7), ("B", "C", 4), ("B", "D", 3),
         ("C", "E", 9), ("D", "E", 6), ("C", "D", 2), ("E", "F", 3), ("D", "F", 8)]
tree, total = kruskal(list("ABCDEF"), edges)
print("Minimum spanning tree (cable network):", tree, "total", total)

pipes = {"s": {"a": 20, "b": 30, "c": 10}, "a": {"b": 40, "t": 30}, "b": {"c": 10, "t": 20},
         "c": {"b": 5, "t": 20}, "t": {}}
value, flow, cut = max_flow(pipes, "s", "t")
print("Maximum flow s -> t:", value, " min-cut source side:", sorted(cut))

project = {"A": (5, []), "B": (3, []), "C": (8, ["A"]), "D": (4, ["A", "B"]),
           "E": (6, ["B"]), "F": (3, ["C", "D"]), "G": (5, ["E", "D"])}
r = cpm(project)
print(f"\nCPM: project length {r['length']}, critical path {' -> '.join(r['critical'])}")
for a in project:
    print(f"  {a}: ES={r['ES'][a]:4} EF={r['EF'][a]:4} LS={r['LS'][a]:4} LF={r['LF'][a]:4} slack={r['slack'][a]}")

est = {"A": ((3, 5, 7), []), "B": ((2, 3, 4), []), "C": ((6, 8, 12), ["A"]),
       "D": ((3, 4, 5), ["A", "B"]), "E": ((4, 6, 8), ["B"]),
       "F": ((2, 3, 4), ["C", "D"]), "G": ((3, 5, 9), ["E", "D"])}
res, mean, var = pert(est)
print(f"\nPERT: mean {mean:.2f}, std {math.sqrt(var):.2f}, "
      f"P(finish <= 18) = {normal_cdf((18 - mean) / math.sqrt(var)):.3f}")
