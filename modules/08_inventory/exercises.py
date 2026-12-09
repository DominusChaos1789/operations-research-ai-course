"""Module 08 - solutions to the exercises in README.md."""
import math

from orlib.inventory import eoq, eoq_backorders, eoq_quantity_discount, newsvendor

print("E8.1 EOQ with lead time longer than the cycle")
r = eoq(D=100, K=100, h=0.02, L=12)       # per-day units: D/day, h per unit per day, L days
print(f"  Q* = {r['Q']:.1f}, cycle = {r['cycle']:.2f} days, reorder point = {r['reorder_point']:.1f}, "
      f"cost/day = {r['TCU']:.2f}")

print("\nE8.2 sensitivity: ordering 20% more than Q*")
r = eoq(D=5000, K=80, h=2)
Q = r["Q"] * 1.2
tc = 80 * 5000 / Q + 2 * Q / 2
print(f"  Q* = {r['Q']:.1f}, TC* = {r['TCU']:.2f}, TC(1.2Q*) = {tc:.2f} (+{100 * (tc / r['TCU'] - 1):.2f}%)")

print("\nE8.3 backorders")
b = eoq_backorders(D=1200, K=60, h=4, p=20)
print(f"  Q* = {b['Q']:.1f}, S* = {b['max_backorder']:.1f}, TC = {b['TCU']:.2f}")

print("\nE8.4 quantity discounts")
print("  ", tuple(round(v, 2) for v in eoq_quantity_discount(4000, 75, 0.2,
                                                              [(0, 5.0), (500, 4.8), (2000, 4.6)])))

print("\nE8.5 newsvendor with goodwill penalty")
n = newsvendor(price=10, cost=6, salvage=2, mu=500, sigma=100, shortage_penalty=3)
print(f"  ratio = {n['critical_ratio']:.4f}, Q* = {n['Q']:.1f}")

print("\nE8.6 safety stock for 95% cycle service, daily demand N(40, 8^2), lead time 9 days")
z = 1.6449
ss = z * 8 * math.sqrt(9)
print(f"  safety stock = {ss:.1f}, reorder point = {40 * 9 + ss:.1f}")
