"""Figures for exercises.md of lecture 3: arcs on the circle (Ex. 7) and discs (Ex. 11)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- Exercise 7: three closed arcs on S^1 ----
fig, ax = plt.subplots(figsize=(5, 5))
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color="lightgray", lw=1)
arcs = [(0, 150, 1.08, "tab:blue", r"$U_1=[0^\circ,150^\circ]$"),
        (120, 270, 1.18, "tab:orange", r"$U_2=[120^\circ,270^\circ]$"),
        (240, 390, 1.28, "tab:green", r"$U_3=[240^\circ,390^\circ]$")]
for a, b, rad, c, lab in arcs:
    th = np.radians(np.linspace(a, b, 200))
    ax.plot(rad * np.cos(th), rad * np.sin(th), color=c, lw=4, label=lab)
    for e in (a, b):
        ax.plot(rad * np.cos(np.radians(e)), rad * np.sin(np.radians(e)), "o", color=c, ms=5)
for ang in (0, 30, 120, 150, 240, 270):
    r = np.radians(ang)
    ax.plot([0.95 * np.cos(r), 1.35 * np.cos(r)], [0.95 * np.sin(r), 1.35 * np.sin(r)], ":", color="gray", lw=0.8)
    ax.text(1.5 * np.cos(r), 1.5 * np.sin(r), f"{ang}°", ha="center", va="center", fontsize=9)
ax.set_aspect("equal"); ax.axis("off")
ax.set_xlim(-1.8, 1.8); ax.set_ylim(-1.8, 1.8)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.12), ncol=1, fontsize=9, frameon=False)
ax.set_title(r"Exercise 7: closed arcs covering $\mathbb{S}^1$")
fig.savefig(os.path.join(HERE, "ex7_arcs.png"), dpi=150, bbox_inches="tight")
plt.close(fig)

# ---- Exercise 11: four points and discs of radius r (sample r = 1.2) ----
fig, axes = plt.subplots(1, 2, figsize=(9, 4.5))
P = np.array([(0, 0), (2, 0), (2, 2), (0, 2)])
ax = axes[0]
for i, p in enumerate(P):
    ax.add_patch(Circle(p, 1.2, alpha=0.15, color="tab:blue"))
    ax.add_patch(Circle(p, 1.2, fill=False, color="tab:blue"))
    ax.plot(*p, "ko")
    ax.text(p[0] + 0.08, p[1] + 0.1, rf"$p_{i+1}$", fontsize=11)
ax.set_aspect("equal"); ax.set_xlim(-1.6, 3.6); ax.set_ylim(-1.6, 3.6)
ax.set_title(r"(a) $P$ with closed discs, sample radius $r=1.2$")
ax.grid(alpha=0.3)

ax = axes[1]
Q = np.array([(0, 0), (2, 0), (1, np.sqrt(3))])
for i, q in enumerate(Q):
    ax.add_patch(Circle(q, 1.08, alpha=0.15, color="tab:red"))
    ax.add_patch(Circle(q, 1.08, fill=False, color="tab:red"))
    ax.plot(*q, "ko")
    ax.text(q[0] + 0.08, q[1] + 0.1, rf"$q_{i+1}$", fontsize=11)
ax.set_aspect("equal"); ax.set_xlim(-1.4, 3.4); ax.set_ylim(-1.4, 3.0)
ax.set_title(r"(b) equilateral triangle, side 2, sample $r=1.08$")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "ex11_discs.png"), dpi=150, bbox_inches="tight")
plt.close(fig)
print("ok")
