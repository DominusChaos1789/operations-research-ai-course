"""Module 08 lab - deterministic and probabilistic inventory models.
Run:  python modules/08_inventory/lab.py
"""
from orlib.inventory import eoq, eoq_backorders, eoq_quantity_discount, newsvendor

# A café uses D = 2,400 kg of coffee per year, ordering cost K = $50, holding h = $3/kg/year,
# lead time 5 days (L = 5/365 years).
r = eoq(D=2400, K=50, h=3, L=5 / 365)
print(f"EOQ: Q* = {r['Q']:.1f} kg, cycle = {r['cycle'] * 365:.1f} days, "
      f"cost/yr = ${r['TCU']:.2f}, reorder at {r['reorder_point']:.1f} kg")

b = eoq_backorders(D=2400, K=50, h=3, p=12)
print(f"With planned shortages (p = $12): Q* = {b['Q']:.1f}, max backorder = {b['max_backorder']:.1f}, "
      f"cost/yr = ${b['TCU']:.2f}")

Q, price, total = eoq_quantity_discount(2400, 50, 0.25, [(0, 12.0), (300, 11.5), (1000, 11.0)])
print(f"Quantity discounts: order {Q:.0f} kg at ${price}/kg, total annual cost ${total:,.2f}")

n = newsvendor(price=5.0, cost=2.0, salvage=0.5, mu=200, sigma=40)
print(f"Newsvendor (fresh croissants): critical ratio {n['critical_ratio']:.3f}, bake {n['Q']:.0f}")
