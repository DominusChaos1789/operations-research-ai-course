"""Module 02 lab - the simplex method, step by step.
Run:  python modules/02_simplex/lab.py
"""
from scipy.optimize import linprog

from orlib.simplex import simplex_max, two_phase

print("=" * 70, "\nA. Workshop model from Module 01, printed tableau by tableau")
res = simplex_max([30, 20], [[2, 1], [1, 1], [1, 0]], [100, 80, 40], verbose=True,
                  names=["tables", "chairs"])
print(f"\nStatus: {res.status}  x = {res.x}  z = {res.objective}  iterations = {res.iterations}")
print("Shadow prices read from the slack columns of row z:", res.duals)

print("=" * 70, "\nB. Unbounded problem: max x1 + x2 s.t. x1 - x2 <= 1")
print(simplex_max([1, 1], [[1, -1]], [1]).status)

print("=" * 70, "\nC. Two-phase method on a minimisation with >= and = constraints")
c = [5, 4, 3]
A = [[1, 1, 1], [2, 1, 0], [0, 1, 2]]
b = [10, 6, 8]
senses = ["=", ">=", ">="]
tp = two_phase(c, A, b, senses, maximize=False)
print(f"two-phase: {tp.status} x = {tp.x.round(4)}  z = {tp.objective:.4f}")
ref = linprog(c, A_ub=[[-2, -1, 0], [0, -1, -2]], b_ub=[-6, -8], A_eq=[[1, 1, 1]], b_eq=[10],
              method="highs")
print(f"HiGHS check: x = {ref.x.round(4)}  z = {ref.fun:.4f}")
