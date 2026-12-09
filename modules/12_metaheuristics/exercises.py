"""Module 12 - solutions to the exercises in README.md."""
import math
import random

import numpy as np

from orlib.metaheuristics import distance_matrix, simulated_annealing, tour_length, two_opt

rng = np.random.default_rng(0)
coords = rng.uniform(0, 100, (30, 2))
D = distance_matrix(coords)

print("E12.1 effect of the cooling rate in simulated annealing (30 cities, 5 seeds each)")
for alpha in (0.95, 0.99, 0.999, 0.9995):
    lengths = [simulated_annealing(D, T0=50, alpha=alpha, iters=20_000, seed=s)[1] for s in range(5)]
    print(f"   alpha = {alpha:<7} mean {np.mean(lengths):7.2f}  best {min(lengths):7.2f}")

print("\nE12.2 random restarts + 2-opt (multi-start local search)")
best = math.inf
for s in range(20):
    t = list(range(30)); random.Random(s).shuffle(t)
    best = min(best, tour_length(two_opt(t, D), D))
print(f"   best of 20 restarts = {best:.2f}")

print("\nE12.3 simulated annealing for a 0/1 knapsack (penalised objective)")
values = [12, 10, 8, 11, 14, 7, 9]
weights = [4, 6, 5, 7, 3, 1, 6]
cap = 15
r = random.Random(1)
x = [0] * 7


def score(sol):
    w = sum(wi for wi, s in zip(weights, sol) if s)
    v = sum(vi for vi, s in zip(values, sol) if s)
    return v - 100 * max(0, w - cap)


cur, T = score(x), 20.0
best_x, best = x[:], cur
for _ in range(5000):
    y = x[:]; k = r.randrange(7); y[k] = 1 - y[k]
    d = score(y) - cur
    if d >= 0 or r.random() < math.exp(d / T):
        x, cur = y, cur + d
        if cur > best:
            best_x, best = x[:], cur
    T *= 0.999
print(f"   SA knapsack value = {best}, items = {[i for i, s in enumerate(best_x) if s]} "
      "(exact DP answer from Module 07 = 44)")
