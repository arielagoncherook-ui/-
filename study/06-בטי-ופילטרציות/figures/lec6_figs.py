"""Lecture 6 figures: 8-vertex complex (beta_1 = 3), two triangulations of S^2,
and the 5-step filtration on a triangle."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
FILL = "#9ecbff"


def draw(ax, pos, edges, tris, title, empty=(), hl=(), hlc="crimson", fs=12):
    for t in tris:
        ax.fill(*zip(*[pos[v] for v in t]), color=FILL, zorder=0)
    for u, v in edges:
        ax.plot(*zip(pos[u], pos[v]), "k-", lw=2, zorder=1)
    for u, v in hl:
        ax.plot(*zip(pos[u], pos[v]), color=hlc, lw=4, zorder=1.5)
    for t in empty:
        cx = sum(pos[v][0] for v in t) / 3; cy = sum(pos[v][1] for v in t) / 3
        ax.text(cx, cy, "empty", ha="center", va="center", color="darkred", fontsize=8)
    for v, p in pos.items():
        ax.plot(*p, "ko", ms=7, zorder=2)
        ax.annotate(str(v), p, textcoords="offset points", xytext=(5, 5), fontsize=fs)
    ax.set_title(title, fontsize=10); ax.set_aspect("equal"); ax.axis("off")


# 1. 8-vertex complex
P = {1: (0, 2.0), 2: (2.2, 2.2), 3: (5.0, 2.2), 7: (1.2, 1.0), 5: (3.8, 0.9), 8: (0, -0.6), 6: (2.0, -0.5), 4: (3.6, -0.5)}
E = [(1, 2), (2, 3), (1, 7), (2, 7), (2, 5), (3, 5), (5, 7), (3, 4), (4, 5), (4, 6), (5, 6), (6, 7), (6, 8), (7, 8)]
T = [(1, 2, 7), (2, 3, 5), (4, 5, 6), (6, 7, 8)]
fig, ax = plt.subplots(figsize=(7.5, 4.6))
draw(ax, P, E, T, "filled 127, 235, 456, 678; empty 257, 567, 345\nV=8, E=14, T=4: dim Z1 = 14-8+1 = 7, dim B1 = 4, β1 = 3",
     empty=[(2, 5, 7), (5, 6, 7), (3, 4, 5)])
fig.tight_layout(); fig.savefig(os.path.join(HERE, "eight_vertices.png"), dpi=140); plt.close(fig)

# 2. two triangulations of S^2 (drawn flattened: one face is the outer region)
fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
P = {"a": (0, 0), "c": (2.4, 0), "b": (1.2, 2.0), "d": (1.2, 0.7)}
E = [("a", "b"), ("a", "c"), ("b", "c"), ("a", "d"), ("b", "d"), ("c", "d")]
draw(axs[0], P, E, [("a", "b", "d"), ("b", "c", "d"), ("a", "c", "d")],
     "tetrahedron shell: V=4, E=6, F=4\n(4th face abc = outer region)")
P = {1: (0, 1.0), 2: (1.0, 2.0), 3: (2.0, 1.0), 4: (1.0, 0.0), 5: (1.0, 1.0), 6: (1.0, 3.2)}
P = {2: (0.2, 0.2), 3: (2.6, 0.2), 4: (2.6, 2.6), 1: (0.2, 2.6), 5: (1.4, 1.4), 6: (-0.6, -0.6)}
E = [(1, 2), (2, 3), (3, 4), (4, 1), (1, 5), (2, 5), (3, 5), (4, 5)]
draw(axs[1], {k: v for k, v in P.items() if k != 6}, E, [(1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 1, 5)],
     "octahedron: V=6, E=12, F=8 (pole 5 inside;\npole 6 = 'point at infinity', joined to 1,2,3,4)")
axs[1].text(1.4, -0.4, "+ triangles 126, 236, 346, 416 outside", ha="center", fontsize=9)
for ax in axs:
    ax.text(0.5, -0.12, "β0=1, β1=0, β2=1", transform=ax.transAxes, ha="center", fontsize=11, color="darkgreen")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "sphere_triangulations.png"), dpi=140); plt.close(fig)

# 3. filtration
P = {1: (0, 0), 3: (2, 0), 2: (1, 1.6)}
steps = [([], [], "X1: β0=3, β1=0"), ([(2, 3)], [], "X2 (+23): β0=2, β1=0"), ([(2, 3), (1, 3)], [], "X3 (+13): β0=1, β1=0"),
         ([(2, 3), (1, 3), (1, 2)], [], "X4 (+12): β0=1, β1=1  birth"), ([(2, 3), (1, 3), (1, 2)], [(1, 2, 3)], "X5 (+123): β0=1, β1=0  death")]
fig, axs = plt.subplots(1, 5, figsize=(16, 3.4))
for ax, (e, t, ttl) in zip(axs, steps):
    draw(ax, P, e, t, ttl)
    ax.set_xlim(-0.4, 2.5); ax.set_ylim(-0.4, 2.0)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "filtration.png"), dpi=140); plt.close(fig)
print("ok")
