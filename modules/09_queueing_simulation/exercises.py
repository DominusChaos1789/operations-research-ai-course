"""Module 09 - solutions to the exercises in README.md."""
import random

from orlib.queueing import mm1, mm1k, mmc, optimal_servers, simulate_mmc

print("E9.1 single pump gas station: lam = 15/h, mu = 20/h")
r = mm1(15, 20)
print(f"  rho={r['rho']}, L={r['L']}, Lq={r['Lq']}, W={r['W'] * 60:.1f} min, Wq={r['Wq'] * 60:.1f} min,"
      f" P(n>=3)={r['rho'] ** 3:.4f}")

print("\nE9.2 one fast server (mu=40) or two slow servers (mu=20 each)? lam = 30/h")
fast, two = mm1(30, 40), mmc(30, 20, 2)
print(f"  W fast = {fast['W'] * 60:.2f} min, W two = {two['W'] * 60:.2f} min;"
      f"  Wq fast = {fast['Wq'] * 60:.2f}, Wq two = {two['Wq'] * 60:.2f}")

print("\nE9.3 call centre: lam = 120 calls/h, mean call 3 min. Smallest c with P(wait) <= 0.2")
c = 7
while mmc(120, 20, c)["P_wait"] > 0.2:
    c += 1
print(f"  c = {c}, P(wait) = {mmc(120, 20, c)['P_wait']:.4f}, Wq = {mmc(120, 20, c)['Wq'] * 3600:.1f} s")

print("\nE9.4 barber shop with 3 chairs in total (K=3), lam=4/h, mu=3/h")
r = mm1k(4, 3, 3)
print(f"  P(lost) = {r['P_block']:.4f}, L = {r['L']:.4f}, lost customers per 8h day = {8 * 4 * r['P_block']:.2f}")

print("\nE9.5 staffing cost: lam=50/h, mu=12/h, $30/server-h, $45/customer-h waiting in system")
print("  ", optimal_servers(50, 12, 30, 45))

print("\nE9.6 Monte Carlo: simulate the M/M/2 of E9.2 and compare with the formula")
s = simulate_mmc(30, 20, 2, n_customers=100_000, seed=7)
print(f"  simulated W = {s['W'] * 60:.2f} min vs formula {two['W'] * 60:.2f} min")

print("\nE9.7 non-exponential service (M/D/1 vs M/M/1, lam=8, mu=10): Pollaczek-Khinchine")
lam, mu = 8, 10
rho = lam / mu
lq_md1 = rho ** 2 / (2 * (1 - rho))
rng = random.Random(3)
t = free = 0.0
waits = []
for _ in range(100_000):
    t += rng.expovariate(lam)
    start = max(t, free)
    free = start + 1 / mu
    waits.append(start - t)
print(f"  Lq M/D/1 = {lq_md1:.3f} (half of M/M/1 Lq = {mm1(lam, mu)['Lq']:.3f}); "
      f"simulated Lq = {lam * sum(waits) / len(waits):.3f}")
