"""Exercise 6: letters I, L, T, Y, X, O as subsets of R^2 (one-dimensional)."""
import numpy as np
import matplotlib.pyplot as plt

letters = {
    "I": [[(0, 0), (0, 2)]],
    "L": [[(0, 2), (0, 0), (1.2, 0)]],
    "T": [[(-1, 2), (1, 2)], [(0, 2), (0, 0)]],
    "Y": [[(-1, 2), (0, 1)], [(1, 2), (0, 1)], [(0, 1), (0, 0)]],
    "X": [[(-1, 0), (1, 2)], [(-1, 2), (1, 0)]],
}
fig, axes = plt.subplots(1, 6, figsize=(12, 2.8))
for ax, (name, segs) in zip(axes, letters.items()):
    for s in segs:
        xs, ys = zip(*s)
        ax.plot(xs, ys, color="navy", lw=3)
    ax.set_title(name, fontsize=16)
th = np.linspace(0, 2 * np.pi, 200)
axes[-1].plot(np.cos(th), 1 + np.sin(th), color="navy", lw=3)
axes[-1].set_title("O", fontsize=16)
# mark the special points
axes[2].plot([0], [2], "o", color="crimson", ms=8)
axes[3].plot([0], [1], "o", color="crimson", ms=8)
axes[4].plot([0], [1], "o", color="crimson", ms=8)
for ax in axes:
    ax.set_aspect("equal")
    ax.set_xlim(-1.5, 1.7)
    ax.set_ylim(-0.4, 2.4)
    ax.axis("off")
fig.suptitle("Letters as subspaces of R^2 (red: branch points)", fontsize=12)
plt.tight_layout()
plt.savefig("ex6_letters.png", dpi=130)
