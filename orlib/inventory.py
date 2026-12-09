"""Inventory models (Taha Ch. 13 & 16; Hillier & Lieberman "Inventory Theory";
Winston "Deterministic EOQ Inventory Models", "Probabilistic Inventory Models").

Notation: D = demand rate, K = setup/ordering cost, h = holding cost per unit per time,
p = shortage (backorder) cost per unit per time, L = lead time.
"""
from __future__ import annotations

import math
from statistics import NormalDist


def eoq(D: float, K: float, h: float, L: float = 0.0):
    """Classic EOQ. Returns dict with Q*, cycle length, total cost per unit time, reorder point."""
    Q = math.sqrt(2 * K * D / h)
    t0 = Q / D
    # reorder point uses the effective lead time inside one cycle (Taha's L_e)
    Le = L - math.floor(L / t0) * t0
    return {"Q": Q, "cycle": t0, "TCU": K * D / Q + h * Q / 2, "reorder_point": Le * D}


def eoq_backorders(D: float, K: float, h: float, p: float):
    """EOQ with planned shortages. Returns Q*, max backorder S*, total cost."""
    Q = math.sqrt(2 * K * D / h) * math.sqrt((p + h) / p)
    S = Q * h / (p + h)
    tc = K * D / Q + h * (Q - S) ** 2 / (2 * Q) + p * S ** 2 / (2 * Q)
    return {"Q": Q, "max_backorder": S, "TCU": tc}


def eoq_quantity_discount(D: float, K: float, holding_rate: float, breaks: list[tuple]):
    """All-units discounts. breaks = [(min_qty, unit_price), ...] sorted ascending.

    holding cost = holding_rate * unit_price. Returns the best (Q, price, total annual cost).
    """
    best = None
    for k, (qmin, price) in enumerate(breaks):
        qmax = breaks[k + 1][0] if k + 1 < len(breaks) else math.inf
        h = holding_rate * price
        Q = max(math.sqrt(2 * K * D / h), qmin)   # raise Q to the break if EOQ is below it
        if Q >= qmax:                              # EOQ beyond this tier: the next tier is cheaper
            continue
        total = D * price + K * D / Q + h * Q / 2
        if best is None or total < best[2]:
            best = (Q, price, total)
    return best


def newsvendor(price: float, cost: float, salvage: float = 0.0, *, mu: float, sigma: float,
               shortage_penalty: float = 0.0):
    """Single-period model with normal demand. Returns optimal order and critical ratio."""
    cu = price - cost + shortage_penalty     # cost of under-stocking one unit
    co = cost - salvage                      # cost of over-stocking one unit
    ratio = cu / (cu + co)
    return {"critical_ratio": ratio, "Q": NormalDist(mu, sigma).inv_cdf(ratio)}


def newsvendor_empirical(samples, price: float, cost: float, salvage: float = 0.0):
    """Data-driven newsvendor: order the critical-ratio quantile of observed/forecast demand."""
    ratio = (price - cost) / (price - salvage)
    s = sorted(samples)
    idx = min(len(s) - 1, max(0, math.ceil(ratio * len(s)) - 1))
    return {"critical_ratio": ratio, "Q": s[idx]}
