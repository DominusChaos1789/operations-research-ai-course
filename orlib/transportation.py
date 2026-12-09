"""Transportation and assignment models (Taha Ch. 5; Hillier & Lieberman "The Transportation
and Assignment Problems"; Winston "Transportation, Assignment, and Transshipment Problems").

* Starting solutions: northwest corner, least cost, Vogel's approximation (VAM)
* Optimisation: MODI / u-v method with stepping-stone cycles
* Assignment: Hungarian algorithm (O(n^3) potentials version)
"""
from __future__ import annotations

from collections import deque

import numpy as np

EPS = 1e-9


def balance(cost, supply, demand):
    """Add a dummy source or destination with zero cost when total supply != total demand."""
    cost = np.asarray(cost, float)
    supply, demand = list(map(float, supply)), list(map(float, demand))
    s, d = sum(supply), sum(demand)
    if s > d + EPS:
        cost = np.hstack([cost, np.zeros((cost.shape[0], 1))]); demand.append(s - d)
    elif d > s + EPS:
        cost = np.vstack([cost, np.zeros((1, cost.shape[1]))]); supply.append(d - s)
    return cost, np.array(supply), np.array(demand)


# ---------------------------------------------------------------- starting solutions
def northwest_corner(supply, demand):
    s, d = np.array(supply, float), np.array(demand, float)
    X = np.zeros((len(s), len(d)))
    basis = []
    i = j = 0
    while i < len(s) and j < len(d):
        q = min(s[i], d[j])
        X[i, j] = q; basis.append((i, j))
        s[i] -= q; d[j] -= q
        if s[i] <= EPS and i < len(s) - 1:
            i += 1
        else:
            j += 1
    return X, basis


def least_cost(cost, supply, demand):
    cost = np.asarray(cost, float)
    s, d = np.array(supply, float), np.array(demand, float)
    X = np.zeros(cost.shape)
    basis = []
    rows, cols = set(range(len(s))), set(range(len(d)))
    while rows and cols:
        i, j = min(((i, j) for i in rows for j in cols), key=lambda ij: cost[ij])
        q = min(s[i], d[j])
        X[i, j] = q; basis.append((i, j))
        s[i] -= q; d[j] -= q
        if s[i] <= EPS and (len(rows) > 1 or d[j] <= EPS):
            rows.discard(i)
        else:
            cols.discard(j)
    return X, basis


def vogel(cost, supply, demand):
    """Vogel's approximation method: allocate where the penalty (2nd-best minus best) is largest."""
    cost = np.asarray(cost, float)
    s, d = np.array(supply, float), np.array(demand, float)
    X = np.zeros(cost.shape)
    basis = []
    rows, cols = set(range(len(s))), set(range(len(d)))

    def penalty(values):
        v = sorted(values)
        return v[1] - v[0] if len(v) > 1 else v[0]

    while rows and cols:
        cand = [(penalty([cost[i, j] for j in cols]), "r", i) for i in rows]
        cand += [(penalty([cost[i, j] for i in rows]), "c", j) for j in cols]
        _, kind, k = max(cand, key=lambda t: t[0])
        if kind == "r":
            i, j = k, min(cols, key=lambda j: cost[k, j])
        else:
            i, j = min(rows, key=lambda i: cost[i, k]), k
        q = min(s[i], d[j])
        X[i, j] = q; basis.append((i, j))
        s[i] -= q; d[j] -= q
        if s[i] <= EPS and (len(rows) > 1 or d[j] <= EPS):
            rows.discard(i)
        else:
            cols.discard(j)
    return X, basis


# ---------------------------------------------------------------- MODI optimisation
def _complete_basis(basis, m, n):
    """A basic solution needs m+n-1 cells forming a spanning tree; add zero cells if degenerate."""
    parent = list(range(m + n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]; a = parent[a]
        return a

    tree = []
    for i, j in basis:
        ri, rj = find(i), find(m + j)
        if ri != rj:
            parent[ri] = rj; tree.append((i, j))
    for i in range(m):
        for j in range(n):
            if len(tree) == m + n - 1:
                return tree
            ri, rj = find(i), find(m + j)
            if ri != rj:
                parent[ri] = rj; tree.append((i, j))
    return tree


def _potentials(cost, basis, m, n):
    u, v = [None] * m, [None] * n
    u[0] = 0.0
    changed = True
    while changed:
        changed = False
        for i, j in basis:
            if u[i] is not None and v[j] is None:
                v[j] = cost[i, j] - u[i]; changed = True
            elif v[j] is not None and u[i] is None:
                u[i] = cost[i, j] - v[j]; changed = True
    return np.array(u, float), np.array(v, float)


def _tree_path(basis, m, start_row, end_col):
    """Path of basic cells from row node to column node in the spanning tree (BFS)."""
    adj = {k: [] for k in range(m + max(j for _, j in basis) + 1)}
    for i, j in basis:
        adj[i].append((m + j, (i, j))); adj[m + j].append((i, (i, j)))
    prev = {start_row: None}
    q = deque([start_row])
    while q:
        node = q.popleft()
        if node == m + end_col:
            break
        for nxt, cell in adj[node]:
            if nxt not in prev:
                prev[nxt] = (node, cell); q.append(nxt)
    path, node = [], m + end_col
    while prev[node] is not None:
        node, cell = prev[node]
        path.append(cell)
    return path[::-1]


def modi(cost, supply, demand, X=None, basis=None, max_iter=200, verbose=False):
    """Optimise a transportation problem with the u-v (MODI) method.

    Returns (X, total_cost, iterations). The problem is balanced automatically.
    """
    cost, supply, demand = balance(cost, supply, demand)
    m, n = cost.shape
    if X is None or X.shape != cost.shape:
        X, basis = vogel(cost, supply, demand)
    X = X.astype(float).copy()
    basis = _complete_basis(basis, m, n)
    for it in range(max_iter):
        u, v = _potentials(cost, basis, m, n)
        reduced = cost - u[:, None] - v[None, :]
        for i, j in basis:
            reduced[i, j] = 0
        i0, j0 = np.unravel_index(np.argmin(reduced), reduced.shape)
        if verbose:
            print(f"iter {it}: cost={np.sum(X * cost):.2f} min reduced={reduced[i0, j0]:.2f}")
        if reduced[i0, j0] >= -EPS:
            return X, float(np.sum(X * cost)), it
        path = _tree_path(basis, m, int(i0), int(j0))
        minus = path[0::2]                      # cells losing flow on the stepping-stone loop
        plus = path[1::2]
        leave = min(minus, key=lambda c: X[c])
        theta = X[leave]
        X[i0, j0] += theta
        for c in minus:
            X[c] -= theta
        for c in plus:
            X[c] += theta
        basis.remove(leave)
        basis.append((int(i0), int(j0)))
    raise RuntimeError("MODI did not converge")


# ---------------------------------------------------------------- assignment
def hungarian(cost):
    """Minimum-cost assignment of n rows to m >= n columns. Returns (assignment, total_cost).

    assignment[i] = column given to row i.
    """
    a = np.asarray(cost, float)
    transposed = a.shape[0] > a.shape[1]
    if transposed:
        a = a.T
    n, m = a.shape
    INF = float("inf")
    u, v = [0.0] * (n + 1), [0.0] * (m + 1)
    p, way = [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0], j0 = i, 0
        minv, used = [INF] * (m + 1), [False] * (m + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], INF, 0
            for j in range(1, m + 1):
                if not used[j]:
                    cur = a[i0 - 1, j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(m + 1):
                if used[j]:
                    u[p[j]] += delta; v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            j1 = way[j0]; p[j0] = p[j1]; j0 = j1
    assign = [-1] * n
    for j in range(1, m + 1):
        if p[j]:
            assign[p[j] - 1] = j - 1
    total = float(sum(a[i, assign[i]] for i in range(n)))
    if transposed:  # map back: rows were columns
        inv = [-1] * m
        for i, j in enumerate(assign):
            inv[j] = i
        return inv, total
    return assign, total
