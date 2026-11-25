"""Subspace topology on Y=[1,3] and a disconnected subspace Y=(1,3)u(3,4) (lecture 1, sections 07-08)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axes = plt.subplots(2, 1, figsize=(11, 5.6))


def dot(ax, x, y, closed, color):
    ax.plot([x], [y], "o", ms=9, mfc=color if closed else "white", mec=color, mew=2)


# (a) subspace topology
ax = axes[0]
ax.annotate("", (5, 0), (-0.5, 0), arrowprops=dict(arrowstyle="->"))
ax.text(5.05, 0, "$\\mathbb{R}$", va="center", fontsize=13)
# Y = [1,3]
ax.plot([1, 3], [0.6, 0.6], color="tab:blue", lw=4)
dot(ax, 1, 0.6, True, "tab:blue"); dot(ax, 3, 0.6, True, "tab:blue")
ax.text(3.2, 0.6, "$Y=[1,3]$", color="tab:blue", va="center", fontsize=12)
# A = (0,2) open in R
ax.plot([0, 2], [0.3, 0.3], color="tab:orange", lw=4)
dot(ax, 0, 0.3, False, "tab:orange"); dot(ax, 2, 0.3, False, "tab:orange")
ax.text(-0.45, 0.3, "$P=(0,2)$", color="tab:orange", va="center", ha="right", fontsize=12)
# intersection [1,2)
ax.plot([1, 2], [1.0, 1.0], color="tab:green", lw=5)
dot(ax, 1, 1.0, True, "tab:green"); dot(ax, 2, 1.0, False, "tab:green")
ax.text(2.2, 1.0, "$P\\cap Y=[1,2)$ : open in $Y$, not open in $\\mathbb{R}$", color="tab:green",
        va="center", fontsize=12)
for x in [0, 1, 2, 3]:
    ax.text(x, -0.25, str(x), ha="center", fontsize=11)
ax.set_xlim(-2, 6); ax.set_ylim(-0.45, 1.25); ax.axis("off")
ax.set_title("Subspace topology: open sets of $Y$ are $P\\cap Y$ with $P$ open in $\\mathbb{R}$")

# (b) disconnected subspace
ax = axes[1]
ax.annotate("", (5, 0), (-0.5, 0), arrowprops=dict(arrowstyle="->"))
ax.text(5.05, 0, "$\\mathbb{R}$", va="center", fontsize=13)
ax.plot([1, 3], [0.4, 0.4], color="tab:red", lw=4)
dot(ax, 1, 0.4, False, "tab:red"); dot(ax, 3, 0.4, False, "tab:red")
ax.plot([3, 4], [0.4, 0.4], color="tab:purple", lw=4)
dot(ax, 3, 0.4, False, "tab:purple"); dot(ax, 4, 0.4, False, "tab:purple")
ax.text(2, 0.65, "$U=(1,3)$", color="tab:red", ha="center", fontsize=12)
ax.text(3.5, 0.65, "$V=(3,4)$", color="tab:purple", ha="center", fontsize=12)
ax.text(3, 0.05, "3 is missing", ha="center", fontsize=10)
for x in [1, 3, 4]:
    ax.text(x, -0.25, str(x), ha="center", fontsize=11)
ax.set_xlim(-2, 6); ax.set_ylim(-0.45, 1.0); ax.axis("off")
ax.set_title("$Y=(1,3)\\cup(3,4)$ is disconnected: $Y=U\\cup V$, $U,V$ open, nonempty, disjoint")

plt.tight_layout()
plt.savefig(os.path.join(HERE, "subspace_connected.png"), dpi=130)
print("saved")
