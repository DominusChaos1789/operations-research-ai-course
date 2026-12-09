"""Heuristics and metaheuristics - the 'AI search' side of OR (Taha Ch. 10-11 "Heuristic
Programming", "Traveling Salesperson Problem"; Hillier & Lieberman "Metaheuristics";
Talbi "Metaheuristics: From Design to Implementation").

Applied to the Traveling Salesperson Problem (TSP). A tour is a list of city indices.
"""
from __future__ import annotations

import itertools
import math
import random

import numpy as np


def distance_matrix(coords) -> np.ndarray:
    xy = np.asarray(coords, float)
    return np.sqrt(((xy[:, None, :] - xy[None, :, :]) ** 2).sum(-1))


def tour_length(tour, D) -> float:
    return float(sum(D[tour[k], tour[(k + 1) % len(tour)]] for k in range(len(tour))))


def brute_force(D):
    """Exact TSP by enumeration - only for n <= 9, used to check the heuristics."""
    n = len(D)
    best = min((tuple([0, *p]) for p in itertools.permutations(range(1, n))),
               key=lambda t: tour_length(t, D))
    return list(best), tour_length(best, D)


def nearest_neighbor(D, start: int = 0):
    n = len(D)
    tour, left = [start], set(range(n)) - {start}
    while left:
        nxt = min(left, key=lambda j: D[tour[-1], j])
        tour.append(nxt); left.remove(nxt)
    return tour


def two_opt(tour, D):
    """Local search: reverse a segment whenever it shortens the tour (first improvement)."""
    tour = list(tour)
    n = len(tour)
    improved = True
    while improved:
        improved = False
        for i in range(n - 1):
            for k in range(i + 2, n if i > 0 else n - 1):
                a, b, c, d = tour[i], tour[i + 1], tour[k], tour[(k + 1) % n]
                if D[a, c] + D[b, d] < D[a, b] + D[c, d] - 1e-12:
                    tour[i + 1:k + 1] = reversed(tour[i + 1:k + 1]); improved = True
    return tour


def simulated_annealing(D, T0: float = 100.0, alpha: float = 0.995, iters: int = 20_000,
                        seed: int = 0):
    """Accept worse moves with probability exp(-delta/T); T cools geometrically."""
    rng = random.Random(seed)
    n = len(D)
    cur = nearest_neighbor(D)
    cur_len = tour_length(cur, D)
    best, best_len, T = cur[:], cur_len, T0
    for _ in range(iters):
        i, k = sorted(rng.sample(range(1, n), 2))
        cand = cur[:i] + cur[i:k + 1][::-1] + cur[k + 1:]          # 2-opt move
        delta = tour_length(cand, D) - cur_len
        if delta < 0 or rng.random() < math.exp(-delta / max(T, 1e-12)):
            cur, cur_len = cand, cur_len + delta
            if cur_len < best_len:
                best, best_len = cur[:], cur_len
        T *= alpha
    return best, best_len


def tabu_search(D, iters: int = 300, tenure: int = 10, seed: int = 0):
    """Best non-tabu swap each iteration; aspiration if it beats the best tour found."""
    rng = random.Random(seed)
    n = len(D)
    cur = nearest_neighbor(D, rng.randrange(n))
    best, best_len = cur[:], tour_length(cur, D)
    tabu: dict[tuple, int] = {}
    for it in range(iters):
        moves = []
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                cand = cur[:]
                cand[i], cand[j] = cand[j], cand[i]
                moves.append((tour_length(cand, D), (cur[i], cur[j]), cand))
        moves.sort(key=lambda m: m[0])
        for length, move, cand in moves:
            if tabu.get(move, -1) < it or length < best_len:
                cur = cand
                tabu[move] = tabu[move[::-1]] = it + tenure
                if length < best_len:
                    best, best_len = cand[:], length
                break
    return best, best_len


def _order_crossover(p1, p2, rng):
    n = len(p1)
    a, b = sorted(rng.sample(range(n), 2))
    child = [None] * n
    child[a:b + 1] = p1[a:b + 1]
    fill = [g for g in p2 if g not in child]
    for i in range(n):
        if child[i] is None:
            child[i] = fill.pop(0)
    return child


def genetic_algorithm(D, pop_size: int = 80, generations: int = 300, mutation: float = 0.2,
                      elite: int = 4, seed: int = 0):
    """GA with tournament selection, order crossover (OX) and inversion mutation."""
    rng = random.Random(seed)
    n = len(D)
    pop = [rng.sample(range(n), n) for _ in range(pop_size - 1)] + [nearest_neighbor(D)]
    history = []
    for _ in range(generations):
        pop.sort(key=lambda t: tour_length(t, D))
        history.append(tour_length(pop[0], D))
        nxt = pop[:elite]
        while len(nxt) < pop_size:
            p1 = min(rng.sample(pop, 3), key=lambda t: tour_length(t, D))
            p2 = min(rng.sample(pop, 3), key=lambda t: tour_length(t, D))
            child = _order_crossover(p1, p2, rng)
            if rng.random() < mutation:
                i, k = sorted(rng.sample(range(n), 2))
                child[i:k + 1] = reversed(child[i:k + 1])
            nxt.append(child)
        pop = nxt
    best = min(pop, key=lambda t: tour_length(t, D))
    return best, tour_length(best, D), history
