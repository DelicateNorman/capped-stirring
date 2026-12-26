"""Regenerate the illustration of the limiting startup calculation."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from clocks import limiting
from scipy.optimize import brentq

ink, sea, rust = "#183349", "#006f60", "#b54823"
plt.rcParams.update(
    {
        "font.size": 11,
        "text.color": ink,
        "axes.labelcolor": ink,
        "axes.titlecolor": ink,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#a5b8bf",
        "xtick.color": ink,
        "ytick.color": ink,
    }
)
fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.7))
fig.subplots_adjust(left=0.075, right=0.97, wspace=0.27, top=0.79, bottom=0.205)
fig.text(
    0.075, 0.907, "How reshaping the interface saves time", fontsize=18, weight="bold"
)
r = np.linspace(0, 4, 1025)
e = np.array([limiting(t) for t in r])
s = np.sqrt(2 * r / 3)
a, b = axes
for ax in axes:
    ax.set_xlim(0, 4)
    ax.set_xlabel(r"Scaled front width  $R=B^2r$")
    ax.grid(axis="y", color="#e4ecee", lw=0.8)
    ax.set_axisbelow(True)
    ax.set_xticks(range(5))
a.set_title("A   Time per unit width", loc="left", weight="bold", pad=10)
a.plot(r, e, color=sea, label="Modified energy requirement", lw=2.3)
a.plot(r, s, color=ink, lw=1.9, ls="--", label="Original energy requirement")
a.axhline(1, color=rust, lw=1.6, label="Speed requirement")
switches = [brentq(lambda t: limiting(t) - 1, u, v) for u, v in [(0, 1), (3, 4)]]
a.scatter(switches, [1, 1], s=38, c=rust, zorder=4, clip_on=False)
a.legend(frameon=False, fontsize=9, loc="lower right")
a.set_ylim(0, 1.82)
b.set_title("B   Accumulated extra time", loc="left", weight="bold", pad=10)
# Integrate the energy-only baseline analytically.
for y, col, desc in [(s, ink, "Slow down only"), (e, sea, "Reshape and slow down")]:
    v = np.maximum(y, 1)
    f = np.r_[0, np.cumsum((v[1:] + v[:-1]) * np.diff(r) / 2)] - (2 * r / 3) ** 1.5
    b.plot(r, f, color=col, lw=2.4, label=desc)
    b.text((2.75 if col == ink else 3.85), f[-1] + (0.03 if col == ink else -0.045), f"{f[-1]:.4f}", color=col, ha="right", weight="bold")
b.set_ylim(0, 0.86)
b.legend(frameon=False, fontsize=9, loc="lower right")
fig.text(
    0.075,
    0.042,
    "Large-cap limit. The larger requirement for each shape sets the clock. Extra time is measured relative to unrestricted energy-optimal stirring.",
    fontsize=9,
)
fig.savefig("startup.png", dpi=180)
