"""Lecture 4 figures: simplicial map example, tetrahedron shell vs shell minus acd,
companion complex a..h, and the hole-vs-filled example (ker vs im)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
FILL = "#9ecbff"


def draw(ax, pos, edges, tris, title, labels=None, color=None, empty=()):
    for t in tris:
        ax.fill(*zip(*[pos[v] for v in t]), color=FILL, zorder=0)
    for u, v in edges:
        ax.plot(*zip(pos[u], pos[v]), "k-", lw=2, zorder=1)
    for t in empty:
        cx = sum(pos[v][0] for v in t) / 3
        cy = sum(pos[v][1] for v in t) / 3
        ax.text(cx, cy, "empty", ha="center", va="center", color="darkred", fontsize=9)
    for v, p in pos.items():
        c = (color or {}).get(v, "k")
        ax.plot(*p, "o", color=c, ms=9, zorder=2)
        lab = labels.get(v, str(v)) if labels else str(v)
        ax.annotate(lab, p, textcoords="offset points", xytext=(6, 6), fontsize=12)
    ax.set_title(title, fontsize=11)
    ax.set_aspect("equal")
    ax.axis("off")


# 1. simplicial map (lecture p.2)
pos1 = {1: (0, 0), 2: (1.6, 0), 6: (0.8, 1.4), 5: (2.4, 1.4), 3: (3.2, 0.1), 4: (3.9, -0.8), 7: (4.2, 1.8)}
e1 = [(1, 2), (1, 6), (2, 6), (2, 3), (2, 5), (3, 5), (5, 6), (5, 7), (3, 4)]
col = {1: "tab:blue", 2: "tab:blue", 6: "tab:blue", 3: "tab:green", 5: "tab:green", 4: "tab:orange", 7: "tab:orange"}
lab = {1: "1→a", 2: "2→a", 6: "6→a", 3: "3→b", 5: "5→b", 4: "4→c", 7: "7→c"}
fig, axs = plt.subplots(1, 2, figsize=(13, 4.5), gridspec_kw={"width_ratios": [3, 2]})
draw(axs[0], pos1, e1, [(1, 2, 6), (2, 3, 5)], "K1: filled 126, 235; empty 256; tails 34, 57", lab, col, empty=[(2, 5, 6)])
pos2 = {"a": (0, 0), "b": (1.5, 0), "c": (3, 0)}
draw(axs[1], pos2, [("a", "b"), ("b", "c")], [], "K2: path a-b-c (ac ∉ K2)",
     color={"a": "tab:blue", "b": "tab:green", "c": "tab:orange"})
axs[1].text(1.5, -0.8, "f(126)={a}   f(235)={a,b}\ng(6)=c would send 16 ↦ {a,c} ∉ K2", ha="center", fontsize=10)
axs[1].set_ylim(-1.4, 0.8)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "simplicial_map.png"), dpi=140); plt.close(fig)

# 2. tetrahedron shell vs shell minus acd (lecture p.3)
P = {"a": (0, 0), "c": (2.4, 0), "b": (1.2, 2.0), "d": (1.3, 0.7)}
E = [("a", "b"), ("a", "c"), ("b", "c"), ("a", "d"), ("b", "d"), ("c", "d")]
fig, axs = plt.subplots(1, 3, figsize=(14, 4.4))
draw(axs[0], P, E, [("a", "b", "d"), ("b", "c", "d"), ("a", "c", "d")], "K1: tetrahedron shell (4 faces)\nβ0=1, β1=0, β2=1")
draw(axs[1], P, E, [("a", "b", "d"), ("b", "c", "d")], "K2 = K1 minus {acd}  (drawn: acd removed)\nβ0=1, β1=0, β2=0")
axs[1].plot(*zip(P["a"], P["c"]), color="crimson", lw=3); axs[1].plot(*zip(P["a"], P["d"]), color="crimson", lw=3)
axs[1].plot(*zip(P["c"], P["d"]), color="crimson", lw=3)
# flattened disk view
Q = {"a": (0, 0), "c": (2.4, 0), "d": (1.2, -1.9), "b": (1.2, -0.7)}
draw(axs[2], Q, [("a", "b"), ("b", "c"), ("a", "c"), ("a", "d"), ("c", "d"), ("b", "d")],
     [("a", "b", "c"), ("a", "b", "d"), ("b", "c", "d")],
     "K2 flattened: b inside: 3 triangles tile a disk\nac+ad+cd = ∂2(abc+abd+bcd)")
for u, v in [("a", "c"), ("a", "d"), ("c", "d")]:
    pass
axs[2].plot(*zip(Q["a"], Q["d"]), color="crimson", lw=3); axs[2].plot(*zip(Q["c"], Q["d"]), color="crimson", lw=3)
axs[2].plot(*zip(Q["a"], Q["c"]), color="crimson", lw=3)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "tetra_shell.png"), dpi=140); plt.close(fig)

# 3. companion complex a..h (lecture p.3-6)
P = {"a": (0, 1.6), "b": (1.2, 2.3), "c": (1.4, 1.2), "d": (3.0, 1.5), "e": (2.5, 0.2), "f": (0.9, 0.0), "g": (1.0, -1.0), "h": (2.6, -1.0)}
E = [("a", "b"), ("a", "c"), ("b", "c"), ("c", "d"), ("c", "e"), ("d", "e"), ("c", "f"), ("f", "e"), ("f", "g"), ("g", "h")]
fig, ax = plt.subplots(figsize=(6.5, 5))
draw(ax, P, E, [("a", "b", "c"), ("c", "d", "e")], "K: 8 vertices, 10 edges, filled abc, cde; cef empty\nM0=8, M1=10, M2=2", empty=[("c", "e", "f")])
fig.tight_layout(); fig.savefig(os.path.join(HERE, "companion_complex.png"), dpi=140); plt.close(fig)

# 4. hole vs filled triangle (lecture p.7-8) + Im ⊆ ker diagram
fig, axs = plt.subplots(1, 2, figsize=(13, 4.6))
P = {"a": (0, 0), "b": (1.0, 1.6), "c": (2.6, 1.6), "d": (1.8, 0)}
draw(axs[0], P, [("a", "b"), ("a", "d"), ("b", "d"), ("b", "c"), ("c", "d")], [("b", "c", "d")],
     "bcd filled, abd empty\nbc+bd+cd ∈ Im ∂2 ;  ab+bd+ad ∈ ker ∂1, not in Im ∂2", empty=[("a", "b", "d")])
for u, v in [("a", "b"), ("b", "d"), ("a", "d")]:
    axs[0].plot(*zip(P[u], P[v]), color="crimson", lw=3)
ax = axs[1]
from matplotlib.patches import Ellipse
for x, name in [(0, "C_p"), (3, "C_{p-1}"), (6, "C_{p-2}")]:
    ax.add_patch(Ellipse((x, 0), 1.8, 3.0, fill=False, lw=2))
    ax.text(x, -1.85, f"${name}$", ha="center", fontsize=13)
ax.add_patch(Ellipse((3, 0), 1.3, 2.0, color="#ffe08a"))
ax.add_patch(Ellipse((3, 0), 0.7, 1.0, color=FILL))
ax.text(3, 0, "Im ∂p", ha="center", va="center", fontsize=9)
ax.text(3, 0.75, "ker ∂p-1", ha="center", fontsize=9)
ax.plot(6, 0, "ro"); ax.text(6.15, 0, "0", color="red", fontsize=12)
ax.annotate("", xy=(2.75, 0.45), xytext=(0.3, 1.2), arrowprops=dict(arrowstyle="->", color="tab:blue"))
ax.annotate("", xy=(2.75, -0.45), xytext=(0.3, -1.2), arrowprops=dict(arrowstyle="->", color="tab:blue"))
ax.text(1.5, 1.25, "∂p", color="tab:blue", fontsize=12)
ax.annotate("", xy=(5.95, 0.05), xytext=(3.55, 0.8), arrowprops=dict(arrowstyle="->", color="tab:brown"))
ax.annotate("", xy=(5.95, -0.05), xytext=(3.55, -0.8), arrowprops=dict(arrowstyle="->", color="tab:brown"))
ax.text(4.6, 0.75, "∂p-1", color="tab:brown", fontsize=12)
ax.set_xlim(-1.2, 7); ax.set_ylim(-2.2, 2); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Im ∂p ⊆ ker ∂p-1 (yellow ring = cycles that are not boundaries)")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "ker_im.png"), dpi=140); plt.close(fig)
print("ok")
