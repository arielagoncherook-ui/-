"""Lecture 3, figure 3.1: (a) realization of C={1,2,3,4,12,13,23,14,24} in R^2; (b) straight-line drawing of K5 in R^2 (forced crossings);
(c) moment-curve placement in R^3 (disjoint edges are skew lines)."""
import os
import itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig = plt.figure(figsize=(17, 5.2))

ax = fig.add_subplot(1, 3, 1)
g = {1: (0, 0), 2: (1, 0), 3: (0, 1), 4: (1, -1)}
for u, v in [(1, 2), (1, 3), (2, 3), (1, 4), (2, 4)]:
    ax.plot(*zip(g[u], g[v]), "k-", lw=2)
for v, p in g.items():
    ax.plot(*p, "ko", ms=8)
    ax.annotate(f"g({v})={p}", p, textcoords="offset points", xytext=(6, 6))
ax.axhline(0, color="gray", lw=0.5); ax.axvline(0, color="gray", lw=0.5)
ax.set_title("(a) g: V(C) -> R^2, two hollow triangles\n123 (y>=0) and 124 (y<=0) share edge 12")
ax.set_xlim(-0.5, 1.8); ax.set_ylim(-1.4, 1.4); ax.set_aspect("equal")

ax = fig.add_subplot(1, 3, 2)
ang = np.pi / 2 + 2 * np.pi * np.arange(5) / 5
P = np.c_[np.cos(ang), np.sin(ang)]
for i, j in itertools.combinations(range(5), 2):
    ax.plot(*zip(P[i], P[j]), "k-", lw=1.6)
ax.plot(P[:, 0], P[:, 1], "ko", ms=8)
# mark the 5 crossings of the pentagram
for i in range(5):
    a, b = P[i], P[(i + 2) % 5]
    c, d = P[(i + 1) % 5], P[(i + 3) % 5]
    M = np.array([b - a, c - d]).T
    s, _ = np.linalg.solve(M, c - a)
    x = a + s * (b - a)
    ax.plot(*x, "rx", ms=11, mew=2.5)
ax.set_title("(b) K5 (k=1) in R^2: crossings (red x)\nare unavoidable - K5 is not planar", color="darkred")
ax.set_aspect("equal"); ax.axis("off")

ax = fig.add_subplot(1, 3, 3, projection="3d")
t = np.linspace(-0.2, 3.2, 200)
ax.plot(t, t**2, t**3, color="gray", lw=1)
ts = [0, 1, 2, 3]
Q = np.array([(s, s**2, s**3) for s in ts])
ax.scatter(Q[:, 0], Q[:, 1], Q[:, 2], color="k", s=30)
ax.plot(*Q[[0, 2]].T, "b-", lw=2.5, label="conv{p0,p2}")
ax.plot(*Q[[1, 3]].T, "r-", lw=2.5, label="conv{p1,p3}")
for i, q in enumerate(Q):
    ax.text(*q, f" p{i}=f({ts[i]})")
ax.set_title("(c) moment curve f(t)=(t,t^2,t^3) in R^3:\n4 points affinely independent -> disjoint edges miss")
ax.legend(loc="upper left")
ax.view_init(20, -50)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "realization.png"), dpi=140)
