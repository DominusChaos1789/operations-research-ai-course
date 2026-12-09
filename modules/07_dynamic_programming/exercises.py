"""Module 07 - solutions to the exercises in README.md."""
import numpy as np

from orlib.dynamic import knapsack_01, production_planning, resource_allocation, value_iteration
from orlib.networks import dijkstra, path_to

print("E7.1 stagecoach (stage network) - DP gives the same answer as Dijkstra")
g = {"A": {"B1": 2, "B2": 4, "B3": 3}, "B1": {"C1": 7, "C2": 4, "C3": 6},
     "B2": {"C1": 3, "C2": 2, "C3": 4}, "B3": {"C1": 4, "C2": 1, "C3": 5},
     "C1": {"D1": 1, "D2": 4}, "C2": {"D1": 6, "D2": 3}, "C3": {"D1": 3, "D2": 3},
     "D1": {"E": 3}, "D2": {"E": 4}, "E": {}}
f = {"E": 0.0}
for stage in (["D1", "D2"], ["C1", "C2", "C3"], ["B1", "B2", "B3"], ["A"]):
    for s in stage:
        f[s] = min(w + f[t] for t, w in g[s].items())
dist, pred = dijkstra(g, "A")
print(f"  DP f(A) = {f['A']}, Dijkstra = {dist['E']}, route {path_to(pred, 'E')}")

print("\nE7.2 knapsack: 7 items, capacity 15")
print("  ", knapsack_01([12, 10, 8, 11, 14, 7, 9], [4, 6, 5, 7, 3, 1, 6], 15))

print("\nE7.3 allocating 4 doctor teams to 3 countries (thousand life-years gained)")
print("  ", resource_allocation([[0, 45, 70, 90, 105], [0, 20, 45, 75, 110], [0, 50, 70, 80, 100]], 4))

print("\nE7.4 lot sizing: demand 3 periods, setup 50, holding 2")
print("  ", production_planning([20, 30, 40], setup_cost=50, hold_cost=2))

print("\nE7.5 gambler's MDP (undiscounted): 'bold' vs 'timid' bets")
# states 0..4 ($), 4 absorbing goal (reward 1 on arrival), 0 absorbing ruin; bet 1 or 2, p(win)=0.4
S, p = 5, 0.4
P = np.zeros((2, S, S)); R = np.zeros((2, S))
for a, bet in enumerate([1, 2]):
    for s in range(S):
        if s in (0, 4):
            P[a, s, s] = 1; continue
        b = min(bet, s, 4 - s)
        win, lose = s + b, s - b
        P[a, s, win] += p; P[a, s, lose] += 1 - p
        R[a, s] = p * (win == 4)
V, pol = value_iteration(P, R, gamma=1.0, max_iter=5_000)
print("   P(reach $4) =", V.round(4), " best bet per state:", [[1, 2][a] for a in pol])
