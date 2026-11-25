"""TDA pipeline: shape -> point cloud -> union of balls at several radii (lecture 1, section 04)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(1)

n = 18
ang = np.sort(rng.uniform(0, 2 * np.pi, n))
ang = np.linspace(0, 2 * np.pi, n, endpoint=False) + rng.normal(0, 0.08, n)
rad = 1 + rng.normal(0, 0.05, n)
P = np.c_[rad * np.cos(ang), rad * np.sin(ang)]

t = np.linspace(0, 2 * np.pi, 400)
fig, axes = plt.subplots(1, 5, figsize=(17, 3.9))

ax = axes[0]
ax.plot(np.cos(t), np.sin(t), "k", lw=2)
ax.set_title("1. shape in reality\n(circle)")

ax = axes[1]
ax.plot(P[:, 0], P[:, 1], "ko", ms=4)
ax.set_title("2. sample = point cloud $P$\n(input to the computer)")

for ax, r, title in [
    (axes[2], 0.12, "3a. $r$ too small:\nmany components, no loop"),
    (axes[3], 0.30, "3b. good $r$:\n1 component, 1 hole"),
    (axes[4], 1.05, "3c. $r$ too large:\nhole is filled"),
]:
    for p in P:
        ax.add_patch(Circle(p, r, fc="tab:blue", alpha=0.18, ec="tab:blue", lw=0.8))
    ax.plot(P[:, 0], P[:, 1], "ko", ms=3)
    ax.set_title(title + f"   ($r={r}$)")

for a in axes:
    a.set_xlim(-2.2, 2.2)
    a.set_ylim(-2.2, 2.2)
    a.set_aspect("equal")
    a.axis("off")

fig.suptitle(r"Union of balls $\bigcup_{p\in P} B_o(p,r)$: its topology depends on the radius $r$", fontsize=13)
plt.tight_layout()
plt.savefig(os.path.join(HERE, "tda_balls.png"), dpi=130)
print("saved")
