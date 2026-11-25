"""Exercise 10 (lecture 1): the point cloud P in R^2. Points only, no balls."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

P = {"p1": (0, 0), "p2": (2, 0), "p3": (2, 2), "p4": (0, 2), "p5": (5, 1)}

fig, ax = plt.subplots(figsize=(6, 3.2))
for name, (x, y) in P.items():
    ax.plot(x, y, "o", color="tab:blue", markersize=8)
    ax.annotate(f"${name[0]}_{name[1]}=({x},{y})$", (x, y), textcoords="offset points",
                xytext=(6, 6), fontsize=10)
ax.set_xlim(-1, 6.5)
ax.set_ylim(-1, 3)
ax.set_aspect("equal")
ax.grid(True, alpha=0.3)
ax.set_xticks(range(-1, 7))
ax.set_yticks(range(-1, 4))
ax.set_title("Point cloud P (Exercise 10)")
fig.tight_layout()
fig.savefig(Path(__file__).with_suffix(".png"), dpi=150)
