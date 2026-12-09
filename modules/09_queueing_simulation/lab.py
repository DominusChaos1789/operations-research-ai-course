"""Module 09 lab - queueing formulas vs discrete-event simulation.
Run:  python modules/09_queueing_simulation/lab.py
"""
from orlib.queueing import mm1, mm1k, mmc, optimal_servers, simulate_mmc

# Bank: customers arrive at 18/hour, each teller serves 10/hour.
print("M/M/1 (lam=8, mu=10):", {k: round(v, 4) for k, v in mm1(8, 10).items()})
print("\nM/M/c with lam=18, mu=10")
for c in (2, 3, 4):
    m = mmc(18, 10, c)
    s = simulate_mmc(18, 10, c, n_customers=60_000, seed=1)
    print(f"  c={c}: Wq formula = {m['Wq'] * 60:6.2f} min | simulation = {s['Wq'] * 60:6.2f} min"
          f" | P(wait) = {m['P_wait']:.3f}")

print("\nM/M/1/K car wash with room for K=4 cars, lam=6, mu=5:")
r = mm1k(6, 5, 4)
print(f"  P(blocked) = {r['P_block']:.3f}, effective rate = {r['lam_eff']:.3f}, W = {r['W'] * 60:.1f} min")

c, cost = optimal_servers(lam=18, mu=10, server_cost=25, wait_cost=40)
print(f"\nCost model ($25/teller-hour, $40/customer-hour in system): use {c} tellers, ${cost:.2f}/hour")
