"""Lecture 5 figures: complex on 1..7 (cycles vs boundaries), hexagon-like complex with
empty 246 (homologous cycles), and the a..e complex (tetra shell + empty cde)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
FILL = "#9ecbff"


def draw(ax, pos, edges, tris, title, empty=(), hl=(), hlc="crimson"):
    for t in tris:
        ax.fill(*zip(*[pos[v] for v in t]), color=FILL, zorder=0)
    for u, v in edges:
        ax.plot(*zip(pos[u], pos[v]), "k-", lw=2, zorder=1)
    for u, v in hl:
        ax.plot(*zip(pos[u], pos[v]), color=hlc, lw=4, zorder=1.5)
    for t in empty:
        cx = sum(pos[v][0] for v in t) / 3; cy = sum(pos[v][1] for v in t) / 3
        ax.text(cx, cy, "empty", ha="center", va="center", color="darkred", fontsize=9)
    for v, p in pos.items():
        ax.plot(*p, "ko", ms=8, zorder=2)
        ax.annotate(str(v), p, textcoords="offset points", xytext=(6, 6), fontsize=12)
    ax.set_title(title, fontsize=11); ax.set_aspect("equal"); ax.axis("off")


# 1. complex 1..7: filled 127, 457, 567; empty 234, 247
P = {1: (0, 0), 2: (1, 1.2), 3: (2, 2.2), 4: (3, 1.2), 7: (2, 0), 5: (4, 0), 6: (3.5, -1.0)}
E = [(1, 2), (1, 7), (2, 7), (2, 3), (3, 4), (2, 4), (4, 7), (4, 5), (5, 7), (5, 6), (6, 7)]
T = [(1, 2, 7), (4, 5, 7), (5, 6, 7)]
fig, axs = plt.subplots(1, 2, figsize=(13, 4.6))
draw(axs[0], P, E, T, "filled 127, 457, 567; empty 234, 247\nred: 23+34+24 is a cycle, not a boundary",
     empty=[(2, 3, 4), (2, 4, 7)], hl=[(2, 3), (3, 4), (2, 4)])
draw(axs[1], P, E, T, "red: 45+56+67+47 = ∂2(457+567) is a boundary\n(shared edge 57 cancels)",
     hl=[(4, 5), (5, 6), (6, 7), (4, 7)])
fig.tight_layout(); fig.savefig(os.path.join(HERE, "cycles_boundaries.png"), dpi=140); plt.close(fig)

# 2. complex with empty middle 246 (lecture p.6-7)
P = {1: (0, 0.3), 2: (1.0, 1.4), 3: (2.0, 2.0), 4: (2.6, 1.4), 6: (1.2, -0.6), 5: (3.0, -0.6)}
E = [(1, 2), (1, 6), (2, 6), (2, 3), (3, 4), (2, 4), (4, 6), (4, 5), (5, 6)]
T = [(1, 2, 6), (2, 3, 4), (4, 5, 6)]
fig, axs = plt.subplots(1, 2, figsize=(13, 4.6))
draw(axs[0], P, E, T, "c = 12+23+34+46+16 (purple) ~ c' = 23+34+45+56+26 (red)\nc + c' = ∂2(126+456)",
     empty=[(2, 4, 6)], hl=[(1, 2), (2, 3), (3, 4), (4, 6), (1, 6)], hlc="purple")
draw(axs[1], P, E, T, "c' (red) vs c'' = 45+56+46 = ∂2(456) (green)\nc' + c'' = 23+34+46+26 ∉ B1: not homologous",
     empty=[(2, 4, 6)], hl=[(2, 3), (3, 4), (4, 5), (5, 6), (2, 6)])
for u, v in [(4, 5), (5, 6), (4, 6)]:
    axs[1].plot(*zip(P[u], P[v]), color="green", lw=2.5, ls="--", zorder=1.7)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "homologous.png"), dpi=140); plt.close(fig)

# 3. a..e complex: four triangles abc, abd, acd, bcd (hollow tetrahedron) + edges ce, de
P = {"a": (0, 0), "b": (1.0, 1.4), "c": (2.6, 1.2), "d": (1.9, 0.1), "e": (1.2, -1.4)}
E = [("a", "b"), ("a", "c"), ("a", "d"), ("b", "c"), ("b", "d"), ("c", "d"), ("c", "e"), ("d", "e")]
fig, ax = plt.subplots(figsize=(6.5, 5))
draw(ax, P, E, [("a", "b", "d"), ("b", "c", "d"), ("a", "b", "c")],
     "hollow tetrahedron abcd (4 faces) + empty triangle cde\nβ0=1, β1=1, β2=1", hl=[("c", "e"), ("d", "e"), ("c", "d")])
fig.tight_layout(); fig.savefig(os.path.join(HERE, "abcde_complex.png"), dpi=140); plt.close(fig)
print("ok")
