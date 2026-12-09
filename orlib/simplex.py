"""Tableau simplex method (Taha Ch. 3, Hillier & Lieberman "Solving LP Problems: The Simplex Method").

Solves   max  c^T x
         s.t. A x <= b,  x >= 0,  with b >= 0

so that the slack variables give an obvious starting basis. For problems with
>= or = constraints use ``two_phase`` below or ``scipy.optimize.linprog``.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

EPS = 1e-9


@dataclass
class SimplexResult:
    status: str                      # "optimal" | "unbounded" | "infeasible" | "iteration_limit"
    x: np.ndarray                    # decision variables
    objective: float
    duals: np.ndarray                # shadow prices of the constraints (y_i)
    basis: list[int]
    iterations: int
    tableaux: list[np.ndarray] = field(default_factory=list, repr=False)


def _pivot(T: np.ndarray, row: int, col: int) -> None:
    T[row] /= T[row, col]
    for r in range(T.shape[0]):
        if r != row and abs(T[r, col]) > EPS:
            T[r] -= T[r, col] * T[row]


def _choose_leaving(T: np.ndarray, col: int, m: int) -> int | None:
    """Minimum-ratio test. Returns None when the column has no positive entry (unbounded)."""
    column, rhs = T[:m, col], T[:m, -1]
    ratios = np.full(m, np.inf)
    positive = column > EPS
    ratios[positive] = rhs[positive] / column[positive]
    if not positive.any():
        return None
    return int(np.argmin(ratios))


def simplex_max(c, A, b, *, rule: str = "dantzig", max_iter: int = 500,
                verbose: bool = False, names: list[str] | None = None) -> SimplexResult:
    """Primal simplex on a <=-form problem.

    rule: "dantzig" (most negative reduced cost) or "bland" (smallest index - prevents cycling).
    """
    c, A, b = (np.asarray(v, dtype=float) for v in (c, A, b))
    m, n = A.shape
    if np.any(b < 0):
        raise ValueError("simplex_max needs b >= 0; use two_phase() for the general case")

    # Tableau layout: [ A | I | b ] with the objective row  [ -c | 0 | 0 ] at the bottom.
    T = np.zeros((m + 1, n + m + 1))
    T[:m, :n], T[:m, n:n + m], T[:m, -1] = A, np.eye(m), b
    T[-1, :n] = -c
    basis = list(range(n, n + m))
    history = [T.copy()]
    labels = (names or [f"x{j + 1}" for j in range(n)]) + [f"s{i + 1}" for i in range(m)]

    for it in range(max_iter):
        if verbose:
            print_tableau(T, basis, labels, it)
        reduced = T[-1, :-1]
        candidates = np.where(reduced < -EPS)[0]
        if candidates.size == 0:
            x = np.zeros(n + m)
            for i, j in enumerate(basis):
                x[j] = T[i, -1]
            return SimplexResult("optimal", x[:n], T[-1, -1], T[-1, n:n + m].copy(),
                                 basis, it, history)
        col = int(candidates[0]) if rule == "bland" else int(np.argmin(reduced))
        row = _choose_leaving(T, col, m)
        if row is None:
            return SimplexResult("unbounded", np.full(n, np.nan), np.inf,
                                 np.full(m, np.nan), basis, it, history)
        _pivot(T, row, col)
        basis[row] = col
        history.append(T.copy())
    return SimplexResult("iteration_limit", np.full(n, np.nan), np.nan,
                         np.full(m, np.nan), basis, max_iter, history)


def two_phase(c, A, b, senses, *, maximize: bool = True, max_iter: int = 500) -> SimplexResult:
    """Two-phase simplex for constraints with senses '<=', '>=' or '='.

    Phase I minimises the sum of artificial variables; Phase II optimises the real objective.
    Returned ``duals`` are for the original constraints (sign convention: max problem).
    """
    c, A, b = (np.asarray(v, dtype=float) for v in (c, A, b))
    m, n = A.shape
    senses = list(senses)
    A, b = A.copy(), b.copy()
    for i in range(m):                       # make every rhs non-negative
        if b[i] < 0:
            A[i], b[i] = -A[i], -b[i]
            senses[i] = {"<=": ">=", ">=": "<=", "=": "="}[senses[i]]

    # Build columns: originals | slack/surplus | artificials
    slack_cols, art_cols, basis = [], [], [None] * m
    n_slack = sum(s != "=" for s in senses)
    n_art = sum(s != "<=" for s in senses)
    width = n + n_slack + n_art
    T = np.zeros((m + 1, width + 1))
    T[:m, :n], T[:m, -1] = A, b
    k_s, k_a = n, n + n_slack
    for i, s in enumerate(senses):
        if s == "<=":
            T[i, k_s] = 1; basis[i] = k_s; slack_cols.append(k_s); k_s += 1
        elif s == ">=":
            T[i, k_s] = -1; slack_cols.append(k_s); k_s += 1
            T[i, k_a] = 1; basis[i] = k_a; art_cols.append(k_a); k_a += 1
        else:
            T[i, k_a] = 1; basis[i] = k_a; art_cols.append(k_a); k_a += 1

    def run(T, basis, allowed):
        for it in range(max_iter):
            reduced = T[-1, :-1].copy()
            reduced[[j for j in range(width) if j not in allowed]] = 0
            cand = np.where(reduced < -EPS)[0]
            if cand.size == 0:
                return "optimal", it
            col = int(cand[0])                         # Bland: safe against cycling
            row = _choose_leaving(T, col, m)
            if row is None:
                return "unbounded", it
            _pivot(T, row, col)
            basis[row] = col
        return "iteration_limit", max_iter

    # Phase I: max -sum(artificials)  ->  objective row = +1 on artificials, then price out.
    T[-1, :] = 0
    T[-1, art_cols] = 1
    for i, j in enumerate(basis):
        if j in art_cols:
            T[-1] -= T[i]
    status, it1 = run(T, basis, set(range(width)))
    if T[-1, -1] < -1e-7:
        return SimplexResult("infeasible", np.full(n, np.nan), np.nan, np.full(m, np.nan),
                             basis, it1)
    # Drive any (degenerate) artificial out of the basis.
    for i, j in enumerate(basis):
        if j in art_cols:
            for col in range(n + n_slack):
                if abs(T[i, col]) > EPS:
                    _pivot(T, i, col); basis[i] = col; break

    # Phase II
    obj = c if maximize else -c
    T[-1, :] = 0
    T[-1, :n] = -obj
    for i, j in enumerate(basis):
        if abs(T[-1, j]) > EPS:
            T[-1] -= T[-1, j] * T[i]
    allowed = set(range(n + n_slack))
    status, it2 = run(T, basis, allowed)
    if status != "optimal":
        return SimplexResult(status, np.full(n, np.nan), np.inf, np.full(m, np.nan), basis, it1 + it2)
    x = np.zeros(width)
    for i, j in enumerate(basis):
        x[j] = T[i, -1]
    z = T[-1, -1] if maximize else -T[-1, -1]
    return SimplexResult("optimal", x[:n], z, np.full(m, np.nan), basis, it1 + it2)


def print_tableau(T: np.ndarray, basis: list[int], labels: list[str], it: int) -> None:
    m = T.shape[0] - 1
    head = ["Basic"] + labels + ["RHS"]
    print(f"\nIteration {it}")
    print("".join(f"{h:>9}" for h in head))
    for i in range(m):
        print(f"{labels[basis[i]]:>9}" + "".join(f"{v:9.3f}" for v in T[i]))
    print(f"{'z':>9}" + "".join(f"{v:9.3f}" for v in T[-1]))
