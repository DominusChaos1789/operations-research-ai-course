"""Module 12 lab - heuristics and metaheuristics (AI search) on the TSP.
Run:  python modules/12_metaheuristics/lab.py
"""
import time

import numpy as np

from orlib.metaheuristics import (brute_force, distance_matrix, genetic_algorithm, nearest_neighbor,
                                  simulated_annealing, tabu_search, tour_length, two_opt)
from orlib.plotting import plot_series, plot_tour

rng = np.random.default_rng(42)

print("A. Small instance (8 cities): heuristics vs the exact optimum")
small = rng.uniform(0, 100, (8, 2))
D = distance_matrix(small)
opt_tour, opt = brute_force(D)
nn = nearest_neighbor(D)
print(f"  exact {opt:.2f} | nearest neighbour {tour_length(nn, D):.2f} | "
      f"NN + 2-opt {tour_length(two_opt(nn, D), D):.2f}")

print("\nB. Larger instance (40 cities): no exact enumeration possible (39!/2 tours)")
coords = rng.uniform(0, 100, (40, 2))
D = distance_matrix(coords)
results = {}
t = time.perf_counter(); tour = nearest_neighbor(D)
results["nearest neighbour"] = (tour, tour_length(tour, D), time.perf_counter() - t)
t = time.perf_counter(); tour = two_opt(nearest_neighbor(D), D)
results["NN + 2-opt"] = (tour, tour_length(tour, D), time.perf_counter() - t)
t = time.perf_counter(); tour, L = simulated_annealing(D, T0=50, alpha=0.9995, iters=30_000)
results["simulated annealing"] = (tour, L, time.perf_counter() - t)
t = time.perf_counter(); tour, L = tabu_search(D, iters=150)
results["tabu search"] = (tour, L, time.perf_counter() - t)
t = time.perf_counter(); tour, L, hist = genetic_algorithm(D, generations=250)
results["genetic algorithm"] = (tour, L, time.perf_counter() - t)
for name, (tour, L, sec) in results.items():
    print(f"  {name:<20} length {L:8.2f}   time {sec:6.2f}s")

best_name = min(results, key=lambda k: results[k][1])
print("Figures:", plot_tour(coords, results[best_name][0], f"Best tour ({best_name})", "m12_best_tour.png"),
      plot_series({"GA best length": hist}, "Genetic algorithm convergence", "generation", "tour length",
                  "m12_ga_convergence.png"))
