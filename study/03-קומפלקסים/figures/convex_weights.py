"""Convex hull as weighted average: 1 point, 2 points (segment), 3 points (triangle)."""
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
INK, SOFT, CLAY, FILL = "#2E2C27", "#6B6A63", "#C6613F", "#F3D9CF"

# --- Panel 1: one point ---
ax = axes[0]
p0 = np.array([0.5, 0.5])
ax.plot(*p0, "o", color=INK, ms=12)
ax.annotate("p0", p0, xytext=(10, 10), textcoords="offset points", fontsize=13)
ax.text(0.5, 0.12, "only weight: a0 = 1\nresult: the point itself", ha="center", fontsize=12, color=SOFT)
ax.set_title("1 point  ->  a point", fontsize=14)

# --- Panel 2: two points ---
ax = axes[1]
p0, p1 = np.array([0.1, 0.5]), np.array([0.9, 0.5])
ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=CLAY, lw=4, zorder=1)
for p, name in [(p0, "p0"), (p1, "p1")]:
    ax.plot(*p, "o", color=INK, ms=12, zorder=3)
    ax.annotate(name, p, xytext=(-8, 12), textcoords="offset points", fontsize=13)
for a1 in [0.25, 0.5, 0.75]:
    q = (1 - a1) * p0 + a1 * p1
    ax.plot(*q, "o", color="white", mec=INK, ms=9, zorder=3)
    ax.annotate(f"{1-a1:.2f}*p0 + {a1:.2f}*p1", q, xytext=(0, -28 if a1 != 0.5 else 22),
                textcoords="offset points", ha="center", fontsize=9.5, color=SOFT)
ax.text(0.5, 0.12, "weights a0 + a1 = 1, both >= 0\nall such points = the segment", ha="center", fontsize=12, color=SOFT)
ax.set_title("2 points  ->  a segment", fontsize=14)

# --- Panel 3: three points ---
ax = axes[2]
P = np.array([[0.1, 0.25], [0.9, 0.25], [0.5, 0.9]])
ax.add_patch(plt.Polygon(P, color=FILL, zorder=0))
ax.add_patch(plt.Polygon(P, fill=False, ec=CLAY, lw=3, zorder=1))
for p, name, off in zip(P, ["p0", "p1", "p2"], [(-22, -6), (8, -6), (-8, 10)]):
    ax.plot(*p, "o", color=INK, ms=12, zorder=3)
    ax.annotate(name, p, xytext=off, textcoords="offset points", fontsize=13)
samples = [((1/3, 1/3, 1/3), "1/3, 1/3, 1/3\n(center)", (0, -30)),
           ((0.5, 0.5, 0.0), "1/2, 1/2, 0\n(edge: a2=0)", (0, -30)),
           ((0.7, 0.1, 0.2), "0.7, 0.1, 0.2", (-10, 10))]
for w, label, off in samples:
    q = np.array(w) @ P
    ax.plot(*q, "o", color="white", mec=INK, ms=9, zorder=3)
    ax.annotate(label, q, xytext=off, textcoords="offset points", ha="center", fontsize=9.5, color=SOFT)
ax.text(0.5, 0.03, "weights a0 + a1 + a2 = 1, all >= 0\nall such points = the filled triangle", ha="center", fontsize=12, color=SOFT)
ax.set_title("3 points  ->  a triangle", fontsize=14)

for ax in axes:
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_aspect("equal"); ax.axis("off")

plt.tight_layout()
out = Path(__file__).with_suffix(".png")
plt.savefig(out, dpi=130, bbox_inches="tight")
print(out)
