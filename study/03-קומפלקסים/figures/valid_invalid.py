"""Lecture 3, figure 1.1: valid geometric complex (two disjoint triangles 123, 456) vs two violations of the intersection rule."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))


def tri(ax, pts, color, labels=None):
    ax.fill(*zip(*pts), color=color, alpha=0.8)
    xs, ys = zip(*(pts + [pts[0]]))
    ax.plot(xs, ys, "k-", lw=2)
    ax.plot(*zip(*pts), "ko", ms=7)
    if labels:
        for p, l in zip(pts, labels):
            ax.annotate(l, p, textcoords="offset points", xytext=(5, 5), fontsize=12)


ax = axs[0]
tri(ax, [(0, 0), (2, 0), (1, 1.6)], "#ffcc80", ["1", "2", "3"])
tri(ax, [(3, 0), (5, 0), (4, 1.6)], "#a5d6a7", ["4", "5", "6"])
ax.set_title("(a) valid: triangles 123 and 456 are disjoint\n|12| ∩ |456| = ∅")
ax.set_xlim(-0.5, 5.5); ax.set_ylim(-0.5, 2); ax.set_aspect("equal"); ax.axis("off")

ax = axs[1]
tri(ax, [(0, 0), (2, 0), (1, 1.6)], "#ffcc80", ["a", "b", "c"])
tri(ax, [(1, 0), (2.2, -1.4), (3, 0.2)], "#a5d6a7", ["d", "e", "f"])
ax.plot([1], [0], "ro", ms=11, mfc="none", mew=2.5)
ax.set_title("(b) invalid: vertex d touches the interior\nof edge ab (not a common face)", color="darkred")
ax.set_xlim(-0.5, 3.5); ax.set_ylim(-1.8, 2); ax.set_aspect("equal"); ax.axis("off")

ax = axs[2]
ax.plot([0, 2], [0, 2], "k-", lw=2); ax.plot([0, 2], [2, 0], "k-", lw=2)
ax.plot([0, 2, 0, 2], [0, 2, 2, 0], "ko", ms=7)
ax.plot([1], [1], "rx", ms=14, mew=3)
ax.set_title("(c) invalid: two edges cross at a point\nthat is a vertex of neither", color="darkred")
ax.set_xlim(-0.5, 2.5); ax.set_ylim(-0.5, 2.5); ax.set_aspect("equal"); ax.axis("off")

fig.tight_layout()
fig.savefig(os.path.join(HERE, "valid_invalid.png"), dpi=140)
