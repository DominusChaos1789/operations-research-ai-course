"""Post-optimal (sensitivity) analysis from the optimal simplex tableau.

Taha Ch. 3-4 ("Sensitivity analysis", "Duality and post-optimal analysis").
Works with results from :func:`orlib.simplex.simplex_max` (max, <= constraints).
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .simplex import EPS, SimplexResult


@dataclass
class Range:
    current: float
    lower: float
    upper: float

    def __str__(self) -> str:
        return f"{self.current:g}  in  [{self.lower:g}, {self.upper:g}]"


def _interval(base: np.ndarray, direction: np.ndarray) -> tuple[float, float]:
    """Largest interval [lo, hi] of d such that base + d*direction >= 0."""
    lo, hi = -np.inf, np.inf
    for b, a in zip(base, direction):
        if a > EPS:
            lo = max(lo, -b / a)
        elif a < -EPS:
            hi = min(hi, -b / a)
    return lo, hi


def rhs_ranging(res: SimplexResult, b) -> list[Range]:
    """Range of each b_i over which the current basis stays optimal (shadow price is valid)."""
    T = res.tableaux[-1]
    m = T.shape[0] - 1
    n = len(res.x)
    B_inv = T[:m, n:n + m]
    x_B = T[:m, -1]
    out = []
    for i, bi in enumerate(np.asarray(b, float)):
        lo, hi = _interval(x_B, B_inv[:, i])
        out.append(Range(bi, bi + lo, bi + hi))
    return out


def cost_ranging(res: SimplexResult, c) -> list[Range]:
    """Range of each objective coefficient c_j keeping the current solution optimal."""
    T = res.tableaux[-1]
    m = T.shape[0] - 1
    c = np.asarray(c, float)
    n = len(c)
    reduced = T[-1, :-1]
    nonbasic = [j for j in range(T.shape[1] - 1) if j not in res.basis]
    out = []
    for k in range(n):
        if k in res.basis:
            r = res.basis.index(k)
            lo, hi = _interval(reduced[nonbasic], T[r, nonbasic])
            out.append(Range(c[k], c[k] + lo, c[k] + hi))
        else:  # non-basic: can rise until its reduced cost hits zero
            out.append(Range(c[k], -np.inf, c[k] + reduced[k]))
    return out


def report(res: SimplexResult, c, b, var_names=None, con_names=None) -> str:
    n, m = len(c), len(b)
    var_names = var_names or [f"x{j + 1}" for j in range(n)]
    con_names = con_names or [f"c{i + 1}" for i in range(m)]
    lines = [f"Optimal objective: {res.objective:.4f}", "", "Variable   value    reduced   cost range"]
    T = res.tableaux[-1]
    for j, (name, r) in enumerate(zip(var_names, cost_ranging(res, c))):
        lines.append(f"{name:<8}{res.x[j]:8.3f}{T[-1, j]:10.3f}   {r}")
    lines += ["", "Constraint  shadow price   rhs range"]
    for name, y, r in zip(con_names, res.duals, rhs_ranging(res, b)):
        lines.append(f"{name:<12}{y:10.3f}     {r}")
    return "\n".join(lines)
