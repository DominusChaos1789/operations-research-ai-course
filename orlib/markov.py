"""Markov chains (Taha Ch. 17; Hillier & Lieberman "Markov Chains"; Winston "Markov Chains")."""
from __future__ import annotations

import numpy as np


def n_step(P, n: int, start=None):
    """n-step transition matrix, or the state distribution after n steps if start is given."""
    Pn = np.linalg.matrix_power(np.asarray(P, float), n)
    return Pn if start is None else np.asarray(start, float) @ Pn


def steady_state(P):
    """Solve pi P = pi, sum(pi) = 1 for an ergodic chain."""
    P = np.asarray(P, float)
    n = P.shape[0]
    A = np.vstack([P.T - np.eye(n), np.ones(n)])
    b = np.zeros(n + 1); b[-1] = 1
    return np.linalg.lstsq(A, b, rcond=None)[0]


def mean_first_passage(P):
    """m[i][j] = expected steps to reach j from i (m[i][i] = mean recurrence time 1/pi_i)."""
    P = np.asarray(P, float)
    n = P.shape[0]
    pi = steady_state(P)
    M = np.zeros((n, n))
    for j in range(n):
        others = [k for k in range(n) if k != j]
        Q = P[np.ix_(others, others)]
        mj = np.linalg.solve(np.eye(n - 1) - Q, np.ones(n - 1))
        M[others, j] = mj
        M[j, j] = 1 / pi[j]
    return M


def absorbing(P, absorbing_states: list[int]):
    """Absorbing chain analysis.

    Returns dict with N = (I-Q)^-1 (expected visits), t = expected steps to absorption,
    B = absorption probabilities (rows: transient states, cols: absorbing states).
    """
    P = np.asarray(P, float)
    transient = [i for i in range(P.shape[0]) if i not in absorbing_states]
    Q = P[np.ix_(transient, transient)]
    R = P[np.ix_(transient, absorbing_states)]
    N = np.linalg.inv(np.eye(len(transient)) - Q)
    return {"transient": transient, "N": N, "t": N.sum(axis=1), "B": N @ R}
