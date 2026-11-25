"""Open balls, the ball-inside-ball argument, and why only FINITE intersections (lecture 1, sections 05, 09)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axes = plt.subplots(1, 3, figsize=(16, 4.8))

# (a) open ball and a point x inside with a smaller ball around it
ax = axes[0]
c, r = np.array([0, 0]), 2.0
x = np.array([0.9, 0.7])
rp = r - np.linalg.norm(x - c)
ax.add_patch(Circle(c, r, fc="tab:blue", alpha=0.15, ec="tab:blue", ls="--", lw=1.5))
ax.add_patch(Circle(x, rp, fc="tab:orange", alpha=0.35, ec="tab:orange", ls="--"))
ax.plot(*c, "ko"); ax.text(c[0] - 0.25, c[1] - 0.3, "$c$", fontsize=13)
ax.plot(*x, "ko"); ax.text(x[0] + 0.05, x[1] + 0.12, "$x$", fontsize=13)
ax.plot([c[0], x[0]], [c[1], x[1]], "k-", lw=1)
u = (x - c) / np.linalg.norm(x - c)
ax.plot([x[0], x[0] + rp * u[0]], [x[1], x[1] + rp * u[1]], color="tab:red", lw=2)
ax.text(1.35, 1.35, "$r' = r - d(x,c)$", color="tab:red", fontsize=12)
ax.set_title("open ball $B_o(c,r)$ is open:\n$B_o(x,r')\\subseteq B_o(c,r)$ (triangle inequality)")
ax.set_xlim(-2.5, 2.8); ax.set_ylim(-2.5, 2.5); ax.set_aspect("equal"); ax.axis("off")

# (b) intersection of two balls is a union of balls
ax = axes[1]
c1, r1 = np.array([-0.6, 0]), 1.5
c2, r2 = np.array([0.7, 0.2]), 1.3
ax.add_patch(Circle(c1, r1, fc="tab:blue", alpha=0.15, ec="tab:blue", ls="--"))
ax.add_patch(Circle(c2, r2, fc="tab:green", alpha=0.15, ec="tab:green", ls="--"))
y = np.array([0.1, 0.4])
s = min(r1 - np.linalg.norm(y - c1), r2 - np.linalg.norm(y - c2))
ax.add_patch(Circle(y, s, fc="tab:orange", alpha=0.5, ec="tab:orange"))
ax.plot(*y, "ko"); ax.text(y[0] + 0.05, y[1] + 0.08, "$y$", fontsize=12)
ax.set_title("$B_1\\cap B_2$ is open: each $y$ has a ball\nof radius $\\min(r_1-d(y,c_1),\\,r_2-d(y,c_2))$")
ax.set_xlim(-2.3, 2.2); ax.set_ylim(-2, 2); ax.set_aspect("equal"); ax.axis("off")

# (c) nested intervals (3-1/n, 3+1/n) shrinking to {3}
ax = axes[2]
ax.axhline(0, color="k", lw=1)
for n in range(1, 7):
    a, b = 3 - 1 / n, 3 + 1 / n
    yv = 0.15 * n
    ax.plot([a, b], [yv, yv], color=plt.cm.viridis(n / 7), lw=3)
    ax.plot([a], [yv], "o", mfc="white", mec=plt.cm.viridis(n / 7))
    ax.plot([b], [yv], "o", mfc="white", mec=plt.cm.viridis(n / 7))
    ax.text(b + 0.05, yv, f"n={n}", fontsize=9, va="center")
ax.plot([3], [0], "ko", ms=7)
ax.text(3, -0.15, "3", ha="center", fontsize=12)
ax.text(3, 1.2, r"$\bigcap_{n\geq 1}(3-\frac{1}{n},3+\frac{1}{n})=\{3\}$ : not open", ha="center", fontsize=12)
ax.set_xlim(1.7, 4.4); ax.set_ylim(-0.4, 1.35); ax.axis("off")
ax.set_title("infinite intersection of open sets need not be open")

plt.tight_layout()
plt.savefig(os.path.join(HERE, "open_sets.png"), dpi=130)
print("saved")
