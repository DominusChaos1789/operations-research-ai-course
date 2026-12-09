"""Module 10 - solutions to the exercises in README.md."""
from orlib.decision import (bayes_posterior, criteria_under_uncertainty, expected_value, evsi,
                            saddle_point, solve_zero_sum)

print("E10.1 farmer: wheat / corn / soy under dry / normal / wet")
alts = ["wheat", "corn", "soy"]
P = [[20, 40, 30], [-10, 60, 80], [15, 35, 45]]
best, scores = criteria_under_uncertainty(P, alpha=0.3)
print("  ", {k: alts[v] for k, v in best.items()})

print("\nE10.2 expected value and EVPI with probabilities 0.25 / 0.5 / 0.25")
ev = expected_value(P, [0.25, 0.5, 0.25])
print(f"   EV = {ev['EV']}, best = {alts[ev['best']]}, EVPI = {ev['EVPI']}")

print("\nE10.3 Bayes: a weather forecast with P(forecast 'dry' | state) = 0.7, 0.2, 0.1")
like = [[0.7, 0.2, 0.1], [0.3, 0.8, 0.9]]
ps, post = bayes_posterior([0.25, 0.5, 0.25], like)
print(f"   P(forecast dry) = {ps[0]:.3f}, posterior | dry = {post[0].round(4)}")
print(f"   EVSI = {evsi(P, [0.25, 0.5, 0.25], like):.3f}")

print("\nE10.4 does this game have a saddle point?")
print("  ", saddle_point([[4, 2, 3], [1, 0, 6], [5, 1, 2]]))

print("\nE10.5 two competing stores choose advertising media (row gains market share points)")
v, x, y = solve_zero_sum([[2, -1, 3], [-3, 4, -2], [1, 0, 1]])
print(f"   value = {v:.4f}, row = {x.round(4)}, column = {y.round(4)}")

print("\nE10.6 rock-paper-scissors")
v, x, y = solve_zero_sum([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])
print(f"   value = {v:.4f}, strategy = {x.round(4)}")
