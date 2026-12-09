"""Module 11 - solutions to the exercises in README.md."""
import numpy as np

from orlib.markov import absorbing, mean_first_passage, n_step, steady_state

print("E11.1 weather chain (sunny, cloudy, rainy)")
P = np.array([[0.6, 0.3, 0.1], [0.3, 0.4, 0.3], [0.2, 0.4, 0.4]])
print("   P(rain in 2 days | sunny today) =", round(n_step(P, 2)[0, 2], 4))
print("   steady state =", steady_state(P).round(4))

print("\nE11.2 machine condition chain with replacement; expected cost per period")
M = np.array([[0.0, 0.875, 0.0625, 0.0625],
              [0.0, 0.75, 0.125, 0.125],
              [0.0, 0.0, 0.5, 0.5],
              [1.0, 0.0, 0.0, 0.0]])
pi = steady_state(M)
costs = np.array([0, 1000, 3000, 6000])
print("   pi =", pi.round(4), " expected cost =", round(float(pi @ costs), 2))

print("\nE11.3 mean recurrence / first passage for E11.1")
print(mean_first_passage(P).round(3))

print("\nE11.4 student progression: 1st year, 2nd year, graduate (abs), drop out (abs)")
S = np.array([[0.15, 0.75, 0.00, 0.10],
              [0.00, 0.10, 0.80, 0.10],
              [0, 0, 1, 0],
              [0, 0, 0, 1]])
r = absorbing(S, [2, 3])
print("   P(graduate | start in 1st year) =", round(r["B"][0, 0], 4),
      " expected years enrolled =", round(r["t"][0], 4))
