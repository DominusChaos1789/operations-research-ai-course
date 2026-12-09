"""Module 10 lab - decision analysis and game theory.
Run:  python modules/10_decision_games/lab.py
"""
from orlib.decision import (criteria_under_uncertainty, expected_value, evsi, saddle_point,
                            solve_zero_sum)

# A restaurant chooses a size (small / medium / large) before knowing demand (low / mid / high).
alts = ["small", "medium", "large"]
payoff = [[60, 70, 75],
          [30, 90, 110],
          [-40, 60, 160]]          # profit in $k
best, _ = criteria_under_uncertainty(payoff, alpha=0.6)
print("Decisions under uncertainty:", {k: alts[v] for k, v in best.items()})

ev = expected_value(payoff, [0.3, 0.5, 0.2])
print(f"Expected value: {dict(zip(alts, ev['EV'].round(1).tolist()))} -> {alts[ev['best']]}, EVPI = {ev['EVPI']:.1f}")

# A market study says 'favourable' or 'unfavourable'. P(signal | state):
likelihood = [[0.2, 0.6, 0.9],     # favourable
              [0.8, 0.4, 0.1]]     # unfavourable
print(f"EVSI of the market study = {evsi(payoff, [0.3, 0.5, 0.2], likelihood):.2f} ($k)")

print("\nZero-sum games")
print("  pure-strategy game:", saddle_point([[3, 5, 4], [2, 1, 6], [4, 6, 5]]))
v, x, y = solve_zero_sum([[3, -1], [-2, 4]])
print(f"  mixed-strategy game: value = {v:.3f}, row plays {x.round(3)}, column plays {y.round(3)}")
