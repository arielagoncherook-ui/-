"""Lecture 3, page 4: C = {1..8, 12,23,13,34,35,36,56,57, 123}: filled 123, hollow 356, isolated 8."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
pos = {1: (0, 0), 2: (1.2, 1.4), 3: (1.6, 0), 4: (2.6, -1.2), 5: (3.4, 0.9), 6: (2.8, 1.9), 7: (4.6, 0.3), 8: (4.6, 2.0)}
edges = [(1, 2), (2, 3), (1, 3), (3, 4), (3, 5), (3, 6), (5, 6), (5, 7)]
fig, axs = plt.subplots(1, 2, figsize=(14, 5))
ax = axs[0]
ax.fill(*zip(*[pos[1], pos[2], pos[3]]), color="#ffcc80")
for u, v in edges:
    ax.plot(*zip(pos[u], pos[v]), "k-", lw=2)
for v, p in pos.items():
    ax.plot(*p, "ko", ms=8)
    ax.annotate(str(v), p, textcoords="offset points", xytext=(6, 6), fontsize=13)
ax.annotate("123 filled", (0.75, 0.35), fontsize=10, color="saddlebrown")
ax.annotate("hollow: 356 ∉ C", (2.35, 0.8), fontsize=9, color="darkred")
ax.annotate("isolated vertex 8", (3.7, 2.3), fontsize=10, color="navy")
ax.set_title("(a) C on V(C)={1,...,8}, dim(C)=2")
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.5, 5.6); ax.set_ylim(-1.6, 3.0)

ax = axs[1]
A = [(0, 0), (1.6, 0), (0.8, 1.4)]
ax.fill(*zip(*A), color="#ffcc80")
xs, ys = zip(*(A + [A[0]])); ax.plot(xs, ys, "k-", lw=2); ax.plot(*zip(*A), "ko", ms=8)
B = [(2.6, 0), (4.2, 0), (3.4, 1.4)]
xs, ys = zip(*(B + [B[0]])); ax.plot(xs, ys, "k-", lw=2); ax.plot(*zip(*B), "ko", ms=8)
ax.text(0.8, -0.45, "{1,2,3,12,13,23,123}\ndim 2 (disk)", ha="center")
ax.text(3.4, -0.45, "{3,5,6,35,36,56}\ndim 1 (circle)", ha="center")
ax.set_title("(b) filled triangle vs hollow triangle")
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.4, 4.6); ax.set_ylim(-1.0, 1.8)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "abstract_complex.png"), dpi=140)
