"""Faces of a tetrahedron by dimension: one example of each."""
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from pathlib import Path

V = {"a": (0, 0, 0), "b": (1, 0, 0), "c": (0.5, 0.9, 0), "d": (0.5, 0.3, 0.85)}
EDGES = [("a", "b"), ("a", "c"), ("a", "d"), ("b", "c"), ("b", "d"), ("c", "d")]
PANELS = [
    ("dim 0: vertex {a}\n1 vertex", ["a"]),
    ("dim 1: edge {a,b}\n2 vertices", ["a", "b"]),
    ("dim 2: triangle {a,b,c}\n3 vertices  (a FACET)", ["a", "b", "c"]),
    ("dim 3: whole {a,b,c,d}\n4 vertices", ["a", "b", "c", "d"]),
]
HL = "#C6613F"

fig = plt.figure(figsize=(14, 4))
for i, (title, face) in enumerate(PANELS):
    ax = fig.add_subplot(1, 4, i + 1, projection="3d")
    for u, w in EDGES:
        ax.plot(*zip(V[u], V[w]), color="#bbbbbb", lw=1)
    if len(face) >= 3:
        tris = [[V[x] for x in t] for t in
                ([face] if len(face) == 3 else
                 [["a", "b", "c"], ["a", "b", "d"], ["a", "c", "d"], ["b", "c", "d"]])]
        ax.add_collection3d(Poly3DCollection(tris, color=HL, alpha=0.35))
    for u, w in EDGES:
        if u in face and w in face:
            ax.plot(*zip(V[u], V[w]), color=HL, lw=3)
    for name, p in V.items():
        on = name in face
        ax.scatter(*p, s=70 if on else 25, color=HL if on else "#888888")
        ax.text(p[0], p[1], p[2] + 0.07, name, fontsize=12)
    ax.set_title(title, fontsize=11)
    ax.set_axis_off()
    ax.view_init(elev=18, azim=-60)

plt.tight_layout()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=110, bbox_inches="tight", pad_inches=0.3)
print(out)
