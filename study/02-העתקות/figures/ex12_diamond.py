"""Exercise 12: P = {(±1,0),(0,±1)} and the union of balls U_r for three radii."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

P = np.array([(1, 0), (0, 1), (-1, 0), (0, -1)], dtype=float)
radii = [0.6, 0.85, 1.1]
titles = ["r = 0.6  (r < sqrt(2)/2)", "r = 0.85  (sqrt(2)/2 < r < 1)", "r = 1.1  (r > 1)"]
fig, axes = plt.subplots(1, 3, figsize=(12, 4.2))
for ax, r, t in zip(axes, radii, titles):
    for p in P:
        ax.add_patch(Circle(p, r, color="steelblue", alpha=0.35, lw=0))
        ax.add_patch(Circle(p, r, fill=False, color="steelblue", lw=1))
    ax.plot(P[:, 0], P[:, 1], "ko", ms=5)
    ax.plot([0], [0], "x", color="crimson", ms=10, mew=2)
    ax.set_title(t)
    ax.set_xlim(-2.3, 2.3)
    ax.set_ylim(-2.3, 2.3)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
fig.suptitle("U_r = union of open balls B_o(p, r); red x = origin", fontsize=12)
plt.tight_layout()
plt.savefig("ex12_diamond.png", dpi=130)
