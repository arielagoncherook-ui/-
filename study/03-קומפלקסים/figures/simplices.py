"""k-simplices for k=0..3, plus two non-examples (affinely dependent points). Lecture 3, topic 1."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = os.path.dirname(os.path.abspath(__file__))
fig = plt.figure(figsize=(16, 4.2))

# 0-simplex
ax = fig.add_subplot(1, 6, 1)
ax.plot([0], [0], "ko", ms=9)
ax.set_title("0-simplex (vertex)\n|S|=1, dim=0")
ax.set_xlim(-1, 1); ax.set_ylim(-1, 1); ax.axis("off")

# 1-simplex
ax = fig.add_subplot(1, 6, 2)
ax.plot([0, 1], [0, 0.4], "k-", lw=2)
ax.plot([0, 1], [0, 0.4], "ko", ms=8)
ax.set_title("1-simplex (edge)\n|S|=2, dim=1")
ax.set_xlim(-0.3, 1.3); ax.set_ylim(-0.6, 1); ax.axis("off")

# 2-simplex
ax = fig.add_subplot(1, 6, 3)
T = [(0, 0), (1, 0), (0.4, 0.9)]
ax.fill(*zip(*T), color="#ffcc80")
xs, ys = zip(*(T + [T[0]]))
ax.plot(xs, ys, "k-", lw=2); ax.plot(*zip(*T), "ko", ms=8)
ax.set_title("2-simplex (triangle)\n|S|=3, dim=2")
ax.set_xlim(-0.2, 1.2); ax.set_ylim(-0.2, 1.1); ax.axis("off")

# 3-simplex
ax = fig.add_subplot(1, 6, 4, projection="3d")
P = [(0, 0, 0), (1, 0, 0), (0.4, 0.9, 0), (0.45, 0.35, 0.9)]
faces = [[P[i] for i in f] for f in [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]]
ax.add_collection3d(Poly3DCollection(faces, facecolor="#90caf9", edgecolor="k", alpha=0.35))
for i in range(4):
    for j in range(i + 1, 4):
        ax.plot(*zip(P[i], P[j]), "k-", lw=1.5)
ax.scatter(*zip(*P), color="k", s=30)
ax.set_title("3-simplex (tetrahedron)\n|S|=4, dim=3")
ax.set_axis_off(); ax.view_init(18, -60)

# non-example: 3 collinear points
ax = fig.add_subplot(1, 6, 5)
ax.plot([0, 2], [0, 1], "r-", lw=2)
ax.plot([0, 1, 2], [0, 0.5, 1], "ro", ms=8)
ax.set_title("NOT a 2-simplex:\n3 collinear points\nconv = segment (dim 1)", color="darkred")
ax.set_xlim(-0.3, 2.3); ax.set_ylim(-0.5, 1.5); ax.axis("off")

# non-example: square in z=0 (exercise 1.1)
ax = fig.add_subplot(1, 6, 6)
S = [(0, 0), (1, 0), (1, 1), (0, 1)]
ax.fill(*zip(*S), color="#ef9a9a")
xs, ys = zip(*(S + [S[0]]))
ax.plot(xs, ys, "r-", lw=2); ax.plot(*zip(*S), "ro", ms=8)
for (x, y), n in zip(S, ["p0", "p1", "p3", "p2"]):
    ax.annotate(n, (x, y), textcoords="offset points", xytext=(5, 5))
ax.set_title("NOT a 3-simplex:\n4 coplanar points (Ex. 1.1)\nconv = flat square", color="darkred")
ax.set_xlim(-0.3, 1.4); ax.set_ylim(-0.3, 1.4); ax.axis("off")

fig.tight_layout()
fig.savefig(os.path.join(HERE, "simplices.png"), dpi=140)
