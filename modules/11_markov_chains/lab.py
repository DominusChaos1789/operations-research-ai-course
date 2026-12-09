"""Module 11 lab - Markov chains.
Run:  python modules/11_markov_chains/lab.py
"""
import numpy as np

from orlib.markov import absorbing, mean_first_passage, n_step, steady_state

# Brand switching among three coffee brands (rows: this month, cols: next month)
P = np.array([[0.80, 0.10, 0.10],
              [0.15, 0.75, 0.10],
              [0.20, 0.20, 0.60]])
print("Market share after 3 months, starting 100% brand A:", n_step(P, 3, [1, 0, 0]).round(4))
pi = steady_state(P)
print("Long-run market share:", pi.round(4))
print("Mean first-passage times (months):\n", mean_first_passage(P).round(2))

# Accounts receivable: states 0-30 days, 31-60 days, paid (absorbing), bad debt (absorbing)
AR = np.array([[0.30, 0.40, 0.30, 0.00],
               [0.00, 0.20, 0.60, 0.20],
               [0.00, 0.00, 1.00, 0.00],
               [0.00, 0.00, 0.00, 1.00]])
r = absorbing(AR, [2, 3])
print("\nAbsorption probabilities [paid, bad debt]:\n", r["B"].round(4))
print("Expected months until an invoice is closed:", r["t"].round(3))
print(f"Of $500k in new invoices, expected bad debt = ${500 * r['B'][0, 1]:.1f}k")
