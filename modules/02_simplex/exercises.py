"""Module 02 - solutions to the exercises in README.md."""
from fractions import Fraction

import numpy as np

from orlib.simplex import simplex_max, two_phase

print("E2.1 three-variable LP by tableau")
r = simplex_max([3, 2, 4], [[1, 1, 2], [2, 0, 1], [2, 2, 1]], [4, 5, 7], verbose=True)
print(f"  x = {[str(Fraction(v).limit_denominator()) for v in r.x]}, z = {Fraction(r.objective).limit_denominator()}")

print("\nE2.2 unbounded?")
r = simplex_max([2, 1], [[1, -1], [2, -3]], [10, 40])
print("  status:", r.status)

print("\nE2.3 two-phase")
r = two_phase([2, 3], [[1, 1], [1, 3], [1, 0]], [4, 6, 5], [">=", ">=", "<="], maximize=False)
print(f"  x = {r.x}, z = {r.objective}")

print("\nE2.4 infeasible?")
r = two_phase([1, 1], [[1, 1], [1, 1]], [2, 5], ["<=", ">="])
print("  status:", r.status)

print("\nE2.5 Beale's cycling example: Dantzig rule vs Bland's rule")
c = [0.75, -20, 0.5, -6]
A = [[0.25, -8, -1, 9], [0.5, -12, -0.5, 3], [0, 0, 1, 0]]
b = [0, 0, 1]
d = simplex_max(c, A, b, rule="dantzig", max_iter=50)
bl = simplex_max(c, A, b, rule="bland")
print(f"  Dantzig: {d.status} after {d.iterations} iterations")
print(f"  Bland:   {bl.status}, z = {bl.objective}, x = {np.round(bl.x, 4)} in {bl.iterations} iterations")
