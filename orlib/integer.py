"""Integer programming by LP-based branch and bound (Taha Ch. 9; Hillier & Lieberman
"Integer Programming"; Winston "Integer Programming").

LP relaxations are solved with SciPy's HiGHS so the branching logic stays in focus.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
from scipy.optimize import linprog


@dataclass
class BBNode:
    bounds: list[tuple]
    depth: int


@dataclass
class BBResult:
    x: np.ndarray | None
    objective: float
    nodes_explored: int
    log: list[str] = field(default_factory=list)


def branch_and_bound(c, A_ub, b_ub, integer: list[int] | None = None, *, A_eq=None, b_eq=None,
                     bounds=None, maximize=True, tol=1e-6, verbose=False) -> BBResult:
    """Depth-first branch and bound.

    integer: indices of integer variables (default: all).
    """
    c = np.asarray(c, float)
    n = len(c)
    integer = list(range(n)) if integer is None else integer
    sign = -1.0 if maximize else 1.0
    best_x, best_z = None, -math.inf if maximize else math.inf
    stack = [BBNode(list(bounds or [(0, None)] * n), 0)]
    explored, log = 0, []

    def better(z):
        return z > best_z + tol if maximize else z < best_z - tol

    while stack:
        node = stack.pop()
        explored += 1
        res = linprog(sign * c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                      bounds=node.bounds, method="highs")
        indent = "  " * node.depth
        if res.status != 0:
            log.append(f"{indent}node {explored}: infeasible -> fathom"); continue
        z = sign * res.fun
        if not better(z):
            log.append(f"{indent}node {explored}: z={z:.3f} not better than incumbent -> fathom")
            continue
        frac = [(j, res.x[j]) for j in integer if abs(res.x[j] - round(res.x[j])) > tol]
        if not frac:
            best_x, best_z = np.round(res.x, 9), z
            log.append(f"{indent}node {explored}: integer z={z:.3f} -> new incumbent")
            continue
        j, val = max(frac, key=lambda t: abs(t[1] - round(t[1])))  # most fractional
        log.append(f"{indent}node {explored}: z={z:.3f}, branch on x{j + 1}={val:.3f}")
        lo, hi = node.bounds[j]
        down = list(node.bounds); down[j] = (lo, math.floor(val))
        up = list(node.bounds); up[j] = (math.ceil(val), hi)
        stack.append(BBNode(up, node.depth + 1))
        stack.append(BBNode(down, node.depth + 1))
    if verbose:
        print("\n".join(log))
    return BBResult(best_x, best_z, explored, log)
