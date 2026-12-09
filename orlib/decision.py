"""Decision analysis and game theory (Taha Ch. 15; Hillier & Lieberman "Decision Analysis",
"Game Theory"; Winston "Decision Making under Uncertainty", "Game Theory").

payoff[i][j] = payoff of alternative i under state of nature j (larger is better).
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import linprog


def criteria_under_uncertainty(payoff, alpha: float = 0.5):
    """Laplace, maximin, maximax, Hurwicz(alpha) and Savage minimax regret. Returns best index per rule."""
    P = np.asarray(payoff, float)
    regret = P.max(axis=0) - P
    scores = {
        "laplace": P.mean(axis=1),
        "maximin": P.min(axis=1),
        "maximax": P.max(axis=1),
        "hurwicz": alpha * P.max(axis=1) + (1 - alpha) * P.min(axis=1),
        "savage": -regret.max(axis=1),
    }
    return {k: int(np.argmax(v)) for k, v in scores.items()}, scores


def expected_value(payoff, probs):
    """Expected-value criterion and EVPI (expected value of perfect information)."""
    P, p = np.asarray(payoff, float), np.asarray(probs, float)
    ev = P @ p
    best = int(np.argmax(ev))
    ev_pi = float(P.max(axis=0) @ p)
    return {"EV": ev, "best": best, "EVPI": ev_pi - float(ev[best])}


def bayes_posterior(prior, likelihood):
    """likelihood[k][j] = P(signal k | state j). Returns (P(signal), posterior[k][j])."""
    prior, L = np.asarray(prior, float), np.asarray(likelihood, float)
    joint = L * prior
    p_signal = joint.sum(axis=1)
    return p_signal, joint / p_signal[:, None]


def evsi(payoff, prior, likelihood):
    """Expected value of sample information."""
    P = np.asarray(payoff, float)
    p_signal, post = bayes_posterior(prior, likelihood)
    with_info = sum(p_signal[k] * (P @ post[k]).max() for k in range(len(p_signal)))
    without = (P @ np.asarray(prior, float)).max()
    return float(with_info - without)


def saddle_point(A):
    """Pure-strategy solution of a zero-sum game (row player maximises). None if no saddle point."""
    A = np.asarray(A, float)
    maximin, minimax = A.min(axis=1).max(), A.max(axis=0).min()
    if np.isclose(maximin, minimax):
        return float(maximin), int(A.min(axis=1).argmax()), int(A.max(axis=0).argmin())
    return None


def solve_zero_sum(A):
    """Mixed strategies by LP. Returns (value, row_strategy, column_strategy)."""
    A = np.asarray(A, float)
    shift = 1 - A.min() if A.min() <= 0 else 0.0      # make the value positive
    B = A + shift
    m, n = B.shape
    # Row player: min sum(u) s.t. B^T u >= 1, u >= 0  -> x = u / sum(u), v = 1 / sum(u)
    r = linprog(np.ones(m), A_ub=-B.T, b_ub=-np.ones(n), bounds=[(0, None)] * m, method="highs")
    s = linprog(-np.ones(n), A_ub=B, b_ub=np.ones(m), bounds=[(0, None)] * n, method="highs")
    v = 1 / r.x.sum()
    return float(v - shift), r.x * v, s.x / s.x.sum()
