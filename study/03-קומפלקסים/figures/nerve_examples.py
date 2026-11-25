"""Lecture 3, figure 4.1: (a) U1,U2,U3 with a common point + U4 meeting only U2 -> nerve = filled triangle + edge;
(b) four convex sets around a hole -> nerve = hollow square (circle); (c) failure: two non-convex arcs covering an annulus."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Wedge, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(2, 3, figsize=(15, 9.5))
cols = ["#ef9a9a", "#90caf9", "#a5d6a7", "#ffe082"]

# (a) cover
ax = axs[0, 0]
cs = [(0, 0), (1.2, 0), (0.6, 1.0)]
for (x, y), c, n in zip(cs, cols, ["U1", "U2", "U3"]):
    ax.add_patch(Circle((x, y), 0.9, color=c, alpha=0.5))
    ax.text(x + (x - 0.6) * 0.6, y + (y - 0.33) * 0.6, n, ha="center", fontsize=12)
ax.add_patch(Ellipse((2.6, -0.3), 1.6, 0.8, color=cols[3], alpha=0.6))
ax.text(2.9, -0.35, "U4", fontsize=12)
ax.plot(0.6, 0.33, "k*", ms=12)
ax.text(0.65, 0.2, "x in U1∩U2∩U3", fontsize=9)
ax.set_xlim(-1.2, 3.6); ax.set_ylim(-1.2, 2.2); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("(a) cover in R^2")
ax = axs[1, 0]
V = {1: (0, 0), 2: (1.2, 0), 3: (0.6, 1.0), 4: (2.6, -0.3)}
ax.fill(*zip(V[1], V[2], V[3]), color="#c5e1a5")
for u, v in [(1, 2), (1, 3), (2, 3), (2, 4)]:
    ax.plot(*zip(V[u], V[v]), "k-", lw=2)
for k, p in V.items():
    ax.plot(*p, "ko", ms=8)
    ax.annotate(f"u{k}", p, textcoords="offset points", xytext=(5, 5), fontsize=12)
ax.set_xlim(-0.5, 3.2); ax.set_ylim(-0.8, 1.5); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("N(U): filled triangle u1u2u3 + edge u2u4")

# (b) four convex sets around a hole
ax = axs[0, 1]
rects = [((-1.5, 0.5), 3.0, 0.9), ((0.6, -1.5), 0.9, 3.0), ((-1.5, -1.4), 3.0, 0.9), ((-1.4, -1.5), 0.9, 3.0)]
names = ["U1", "U2", "U3", "U4"]
# shrink so that opposite sets are disjoint and only consecutive ones overlap
rects = [((-1.0, 0.5), 2.0, 0.9), ((0.5, -1.0), 0.9, 2.0), ((-1.0, -1.4), 2.0, 0.9), ((-1.4, -1.0), 0.9, 2.0)]
for (xy, w, h), c in zip(rects, cols):
    ax.add_patch(Rectangle(xy, w, h, color=c, alpha=0.5))
for n, p in zip(names, [(0, 0.95), (0.95, 0), (0, -0.95), (-0.95, 0)]):
    ax.text(*p, n, ha="center", va="center", fontsize=12)
ax.set_xlim(-1.8, 1.8); ax.set_ylim(-1.8, 1.8); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("(b) 4 convex sets, consecutive ones meet,\nU1∩U3 = U2∩U4 = ∅: union has a hole")
ax = axs[1, 1]
Q = {1: (0, 1), 2: (1, 0), 3: (0, -1), 4: (-1, 0)}
for u, v in [(1, 2), (2, 3), (3, 4), (4, 1)]:
    ax.plot(*zip(Q[u], Q[v]), "k-", lw=2)
for k, p in Q.items():
    ax.plot(*p, "ko", ms=8)
    ax.annotate(f"u{k}", p, textcoords="offset points", xytext=(6, 6), fontsize=12)
ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.6, 1.6); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("N(U) = hollow square ≃ S^1  (Nerve Thm holds)")

# (c) failure
ax = axs[0, 2]
ax.add_patch(Wedge((0, 0), 1.3, -20, 200, width=0.5, color=cols[0], alpha=0.55))
ax.add_patch(Wedge((0, 0), 1.3, 160, 380, width=0.5, color=cols[1], alpha=0.55))
ax.text(0, 1.05, "U1", ha="center", fontsize=12)
ax.text(0, -1.1, "U2", ha="center", fontsize=12)
ax.text(1.4, 0.1, "piece 1", fontsize=9)
ax.text(-2.0, 0.1, "piece 2", fontsize=9)
ax.set_xlim(-2.1, 2.1); ax.set_ylim(-1.6, 1.6); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("(c) two non-convex arcs: U1∩U2 has two\ncomponents (not contractible); union ≃ S^1", color="darkred")
ax = axs[1, 2]
ax.plot([-0.6, 0.6], [0, 0], "k-", lw=2)
ax.plot([-0.6, 0.6], [0, 0], "ko", ms=8)
ax.text(-0.6, 0.12, "u1", ha="center", fontsize=12)
ax.text(0.6, 0.12, "u2", ha="center", fontsize=12)
ax.set_xlim(-1.2, 1.2); ax.set_ylim(-0.8, 0.8); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("N(U) = one edge ≃ point, not ≃ S^1\n(Nerve Thm hypothesis fails)", color="darkred")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "nerve_examples.png"), dpi=130)
