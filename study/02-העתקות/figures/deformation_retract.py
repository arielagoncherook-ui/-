"""Book Def 1.21 / Fact 1.1: deformation retractions (annulus -> circle, disk -> point, punctured plane -> S^1)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(1, 3, figsize=(15, 5))
th = np.linspace(0, 2 * np.pi, 300)

ax = axs[0]
ax.fill(np.r_[2 * np.cos(th), np.cos(th[::-1])], np.r_[2 * np.sin(th), np.sin(th[::-1])],
        color="tab:blue", alpha=0.2)
ax.plot(1.5 * np.cos(th), 1.5 * np.sin(th), "tab:red", lw=3)
for a in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    for r0 in [1.05, 1.95]:
        ax.annotate("", xy=(1.5 * np.cos(a), 1.5 * np.sin(a)), xytext=(r0 * np.cos(a), r0 * np.sin(a)),
                    arrowprops=dict(arrowstyle="->", color="k", lw=0.8))
ax.set_title("annulus $1\\leq\\|x\\|\\leq 2$ onto the circle $\\|x\\|=3/2$\n"
             "$R(x,t)=(1-t)x+t\\,\\frac{3}{2}\\,\\frac{x}{\\|x\\|}$", fontsize=11)

ax = axs[1]
ax.fill(np.cos(th), np.sin(th), color="tab:blue", alpha=0.2)
ax.plot(0.3, -0.2, "ro", ms=8)
for a in np.linspace(0, 2 * np.pi, 12, endpoint=False):
    ax.annotate("", xy=(0.3, -0.2), xytext=(0.95 * np.cos(a), 0.95 * np.sin(a)),
                arrowprops=dict(arrowstyle="->", color="k", lw=0.8))
ax.text(0.35, -0.35, "$q$", fontsize=13, color="tab:red")
ax.set_title("disk $\\mathbb{B}^2$ onto a point $\\{q\\}$\n$R(x,t)=(1-t)x+tq$", fontsize=11)

ax = axs[2]
for r0 in [0.25, 0.5, 1.6, 2.2]:
    for a in np.linspace(0, 2 * np.pi, 10, endpoint=False):
        ax.annotate("", xy=(np.cos(a), np.sin(a)), xytext=(r0 * np.cos(a), r0 * np.sin(a)),
                    arrowprops=dict(arrowstyle="->", color="gray", lw=0.7))
ax.plot(np.cos(th), np.sin(th), "tab:red", lw=3)
ax.plot(0, 0, "o", mfc="white", mec="k", ms=9, mew=2)
ax.text(0.08, 0.08, "$o$ removed", fontsize=10)
ax.set_title("$\\mathbb{R}^2\\setminus\\{o\\}$ onto $\\mathbb{S}^1$ (book Exercise 10a, $k=2$)\n"
             "$R(x,t)=(1-t)x+t\\,x/\\|x\\|$", fontsize=11)
for ax in axs:
    ax.set_aspect("equal")
    ax.axis("off")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "deformation_retract.png"), dpi=130)
