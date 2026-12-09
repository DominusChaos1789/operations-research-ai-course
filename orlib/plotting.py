"""Plot helpers (matplotlib, headless-safe). Figures are saved to ./figures/."""
from __future__ import annotations

from pathlib import Path

import numpy as np

FIG_DIR = Path("figures")


def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    return plt


def plot_lp_2d(A, b, c, optimum=None, xmax=None, ymax=None, labels=None, title="Feasible region",
               filename="lp_2d.png"):
    """Graphical method for 2-variable LPs with constraints A x <= b, x >= 0."""
    plt = _plt()
    A, b = np.asarray(A, float), np.asarray(b, float)
    xmax = xmax or float(max(b[i] / A[i, 0] for i in range(len(b)) if A[i, 0] > 0)) * 1.2
    ymax = ymax or float(max(b[i] / A[i, 1] for i in range(len(b)) if A[i, 1] > 0)) * 1.2
    X, Y = np.meshgrid(np.linspace(0, xmax, 400), np.linspace(0, ymax, 400))
    feasible = np.all([A[i, 0] * X + A[i, 1] * Y <= b[i] + 1e-9 for i in range(len(b))], axis=0)
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.imshow(feasible, extent=(0, xmax, 0, ymax), origin="lower", cmap="Greens", alpha=0.3,
              aspect="auto")
    xs = np.linspace(0, xmax, 200)
    for i in range(len(b)):
        name = labels[i] if labels else f"c{i + 1}"
        if abs(A[i, 1]) > 1e-12:
            ax.plot(xs, (b[i] - A[i, 0] * xs) / A[i, 1], label=name)
        else:
            ax.axvline(b[i] / A[i, 0], label=name, color="gray", ls="--")
    if optimum is not None:
        z = c[0] * optimum[0] + c[1] * optimum[1]
        if abs(c[1]) > 1e-12:
            ax.plot(xs, (z - c[0] * xs) / c[1], "k:", label=f"z = {z:g}")
        ax.plot(*optimum, "ro", ms=8, label=f"optimum {tuple(np.round(optimum, 3))}")
    ax.set(xlim=(0, xmax), ylim=(0, ymax), xlabel="x1", ylabel="x2", title=title)
    ax.legend(fontsize=8)
    FIG_DIR.mkdir(exist_ok=True)
    path = FIG_DIR / filename
    fig.savefig(path, dpi=120, bbox_inches="tight"); plt.close(fig)
    return path


def plot_tour(coords, tour, title, filename):
    plt = _plt()
    xy = np.asarray(coords, float)
    cyc = list(tour) + [tour[0]]
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.plot(xy[cyc, 0], xy[cyc, 1], "-o", ms=4)
    ax.set_title(title)
    FIG_DIR.mkdir(exist_ok=True)
    path = FIG_DIR / filename
    fig.savefig(path, dpi=120, bbox_inches="tight"); plt.close(fig)
    return path


def plot_series(series: dict, title, xlabel, ylabel, filename):
    plt = _plt()
    fig, ax = plt.subplots(figsize=(6, 4))
    for name, ys in series.items():
        ax.plot(ys, label=name)
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    ax.legend()
    FIG_DIR.mkdir(exist_ok=True)
    path = FIG_DIR / filename
    fig.savefig(path, dpi=120, bbox_inches="tight"); plt.close(fig)
    return path
