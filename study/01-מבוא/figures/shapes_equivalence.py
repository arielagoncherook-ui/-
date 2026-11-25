"""Equivalent vs. non-equivalent 1-dimensional shapes (lecture 1, sections 01-03)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
t = np.linspace(0, 2 * np.pi, 600)

fig, axes = plt.subplots(2, 4, figsize=(13, 7.6))

# ---- top row: all homeomorphic to the circle S^1 ----
ax = axes[0, 0]
ax.plot(np.cos(t), np.sin(t), color="tab:blue", lw=2)
ax.set_title("circle $\\mathbb{S}^1$")

ax = axes[0, 1]
k = np.arange(6)
ax.plot(np.cos(2 * np.pi * k / 5 + np.pi / 2), np.sin(2 * np.pi * k / 5 + np.pi / 2), color="tab:blue", lw=2)
ax.set_title("pentagon")

ax = axes[0, 2]
r = 1 + 0.3 * np.sin(3 * t) + 0.15 * np.cos(5 * t)
ax.plot(r * np.cos(t), r * np.sin(t), color="tab:blue", lw=2)
ax.set_title("free closed curve")

ax = axes[0, 3]
r = 1 + 0.12 * np.sign(np.sin(40 * t)) * np.abs(np.sin(40 * t)) ** 0.3
ax.plot(r * np.cos(t), r * np.sin(t), color="tab:blue", lw=1.5)
ax.set_title("noisy loop")

for a in axes[0]:
    a.text(0.5, 0.0, r"$\beta_0=1,\ \beta_1=1$", transform=a.transAxes, ha="center", fontsize=11)

# ---- bottom row: NOT homeomorphic to each other ----
ax = axes[1, 0]
ax.plot(np.cos(t), np.sin(t), color="tab:red", lw=2)
ax.set_title("single circle")
ax.text(0.5, 0.0, r"$\beta_0=1,\ \beta_1=1$", transform=ax.transAxes, ha="center", fontsize=11)

ax = axes[1, 1]
ax.plot(np.cos(t) - 1, np.sin(t), color="tab:red", lw=2)
ax.plot(np.cos(t) + 1, np.sin(t), color="tab:red", lw=2)
ax.plot([0], [0], "ko", ms=7)
ax.annotate("glued point", (0, 0), (0.5, -1.45), arrowprops=dict(arrowstyle="->"), fontsize=10)
ax.set_title("figure eight (two touching circles)")
ax.text(0.5, 0.0, r"$\beta_0=1,\ \beta_1=2$", transform=ax.transAxes, ha="center", fontsize=11)

ax = axes[1, 2]
ax.plot(np.cos(t), np.sin(t), color="tab:red", lw=2)
ax.plot(0.5 * np.cos(t), 0.5 * np.sin(t), color="tab:red", lw=2)
ax.set_title("two nested circles")
ax.text(0.5, 0.0, r"$\beta_0=2,\ \beta_1=2$", transform=ax.transAxes, ha="center", fontsize=11)

ax = axes[1, 3]
# remove a point: circle minus point stays connected, figure eight minus centre splits
tt = np.linspace(0.12, 2 * np.pi - 0.12, 400)
ax.plot(np.cos(tt) - 1, np.sin(tt), color="tab:green", lw=2)
ax.plot(np.cos(tt + np.pi) + 1, np.sin(tt + np.pi), color="tab:purple", lw=2)
ax.plot([0], [0], "o", mfc="white", mec="k", ms=8)
ax.set_title("figure eight minus the glued point:\n2 components (circle minus a point: 1)", fontsize=9)

for a in axes.flat:
    a.set_xlim(-2.3, 2.3)
    a.set_ylim(-1.9, 1.6)
    a.set_aspect("equal")
    a.axis("off")

fig.text(0.5, 0.95, "Top: all homeomorphic (same 'shape').   Bottom: pairwise NOT homeomorphic.",
         ha="center", fontsize=13)
plt.tight_layout(rect=[0, 0, 1, 0.93], h_pad=2.0)
plt.savefig(os.path.join(HERE, "shapes_equivalence.png"), dpi=130)
print("saved")
