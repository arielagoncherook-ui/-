"""int / cl / bd of A=[1,3) in R (lecture vs book) and of the closed disk |x|<=3 (lecture 1, section 06)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

HERE = os.path.dirname(os.path.abspath(__file__))
fig = plt.figure(figsize=(15, 5.2))
ax = fig.add_axes([0.02, 0.05, 0.6, 0.9])


def seg(y, a, b, closed_a, closed_b, color, label):
    ax.plot([a, b], [y, y], color=color, lw=4)
    ax.plot([a], [y], "o", ms=9, mfc=color if closed_a else "white", mec=color, mew=2)
    ax.plot([b], [y], "o", ms=9, mfc=color if closed_b else "white", mec=color, mew=2)
    ax.text(0.0, y, label, ha="right", va="center", fontsize=12)


def pts(y, xs, color, label):
    for x in xs:
        ax.plot([x], [y], "o", ms=10, color=color)
    ax.text(0.0, y, label, ha="right", va="center", fontsize=12)


rows = [5, 4, 3, 2, 1]
seg(rows[0], 1, 3, True, False, "k", "$A=[1,3)$")
seg(rows[1], 1, 3, False, False, "tab:blue", "Int $A=(1,3)$")
seg(rows[2], 1, 3, True, True, "tab:green", "Cl $A=[1,3]$")
pts(rows[3], [1], "tab:red", "lecture: $A\\setminus$Int $A=\\{1\\}$")
pts(rows[4], [1, 3], "tab:purple", "book: Cl $A\\setminus$Int $A=\\{1,3\\}$")
for y in rows:
    ax.plot([0.3, 3.8], [y, y], color="lightgray", lw=1, zorder=0)
ax.set_xlim(-2.6, 4)
ax.set_ylim(0.4, 5.6)
ax.set_xticks([1, 3])
ax.axis("off")
for x in [1, 3]:
    ax.text(x, 0.55, str(x), ha="center", fontsize=12)
ax.set_title("$A=[1,3)\\subseteq\\mathbb{R}$: the two definitions of the boundary differ", fontsize=13)

ax2 = fig.add_axes([0.66, 0.08, 0.32, 0.84])
ax2.add_patch(Circle((0, 0), 3, fc="tab:blue", alpha=0.2, ec="tab:red", lw=3))
ax2.plot([2.12], [2.12], "ko")
ax2.add_patch(Circle((2.12, 2.12), 0.6, fc="none", ec="k", ls="--"))
ax2.text(2.3, 2.85, "boundary point:\nno ball inside $A$", fontsize=10)
q = np.array([4.0, -1.5])
eps = np.linalg.norm(q) - 3
ax2.plot(*q, "ko")
ax2.add_patch(Circle(q, eps, fc="tab:orange", alpha=0.3, ec="tab:orange", ls="--"))
ax2.text(q[0] - 0.6, q[1] - 1.4, "$\\varepsilon=|x|-3$", fontsize=11)
ax2.text(-1.6, -0.3, "Int $A$: $|x|<3$", fontsize=11)
ax2.text(-2.2, -3.8, "Bd $A$: $|x|=3$ (red)", fontsize=11, color="tab:red")
ax2.set_xlim(-4, 5.5); ax2.set_ylim(-4.5, 4.5); ax2.set_aspect("equal"); ax2.axis("off")
ax2.set_title("$A=\\{x\\in\\mathbb{R}^2: |x|\\leq 3\\}$ is closed")

plt.savefig(os.path.join(HERE, "int_cl_bd.png"), dpi=130)
print("saved")
