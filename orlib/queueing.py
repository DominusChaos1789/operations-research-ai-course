"""Queueing models (Taha Ch. 18; Hillier & Lieberman "Queueing Theory"; Winston "Queuing Theory";
Gross, Shortle, Thompson & Harris "Fundamentals of Queueing Theory").

lam = arrival rate, mu = service rate per server, c = servers, K = system capacity.
All outputs use Little's law L = lam_eff * W.
"""
from __future__ import annotations

import heapq
import math
import random


def mm1(lam: float, mu: float):
    if lam >= mu:
        raise ValueError("unstable: need lam < mu")
    rho = lam / mu
    L = rho / (1 - rho)
    Lq = rho ** 2 / (1 - rho)
    return {"rho": rho, "P0": 1 - rho, "L": L, "Lq": Lq, "W": L / lam, "Wq": Lq / lam}


def mmc(lam: float, mu: float, c: int):
    """M/M/c (Erlang C)."""
    r = lam / mu
    rho = r / c
    if rho >= 1:
        raise ValueError("unstable: need lam < c*mu")
    s = sum(r ** n / math.factorial(n) for n in range(c))
    tail = r ** c / (math.factorial(c) * (1 - rho))
    P0 = 1 / (s + tail)
    Pwait = tail * P0                         # Erlang C: probability an arrival waits
    Lq = Pwait * rho / (1 - rho)
    Wq = Lq / lam
    return {"rho": rho, "P0": P0, "P_wait": Pwait, "Lq": Lq, "Wq": Wq,
            "W": Wq + 1 / mu, "L": Lq + r}


def mm1k(lam: float, mu: float, K: int):
    """M/M/1/K: finite capacity K (arrivals that find K customers are lost)."""
    rho = lam / mu
    if abs(rho - 1) < 1e-12:
        P = [1 / (K + 1)] * (K + 1)
    else:
        P0 = (1 - rho) / (1 - rho ** (K + 1))
        P = [P0 * rho ** n for n in range(K + 1)]
    L = sum(n * p for n, p in enumerate(P))
    lam_eff = lam * (1 - P[K])
    Lq = L - (1 - P[0])
    return {"P": P, "P_block": P[K], "lam_eff": lam_eff, "L": L, "Lq": Lq,
            "W": L / lam_eff, "Wq": Lq / lam_eff}


def simulate_mmc(lam: float, mu: float, c: int, n_customers: int = 50_000, seed: int = 0,
                 warmup: int = 1_000):
    """Discrete-event simulation of an M/M/c FIFO queue. Returns estimated Wq and W."""
    rng = random.Random(seed)
    free_at = [0.0] * c                      # min-heap of times each server becomes free
    heapq.heapify(free_at)
    t = 0.0
    waits, systems = [], []
    for k in range(n_customers):
        t += rng.expovariate(lam)
        server_free = heapq.heappop(free_at)
        start = max(t, server_free)
        finish = start + rng.expovariate(mu)
        heapq.heappush(free_at, finish)
        if k >= warmup:
            waits.append(start - t); systems.append(finish - t)
    return {"Wq": sum(waits) / len(waits), "W": sum(systems) / len(systems)}


def optimal_servers(lam: float, mu: float, server_cost: float, wait_cost: float, c_max: int = 50):
    """Cost model: choose c minimising server_cost*c + wait_cost*L (Taha 'Queuing decision models')."""
    best = None
    for c in range(math.floor(lam / mu) + 1, c_max + 1):
        total = server_cost * c + wait_cost * mmc(lam, mu, c)["L"]
        if best is None or total < best[1]:
            best = (c, total)
    return best
