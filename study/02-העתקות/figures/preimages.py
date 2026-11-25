"""Lecture 2: preimage f^{-1}((1,4)) for f(x)=x^2, and preimages under the step function g."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(1, 3, figsize=(16, 5))

# Panel 1: parabola
ax = axs[0]
x = np.linspace(-2.6, 2.6, 400)
ax.plot(x, x**2, "k", lw=2, label="$f(x)=x^2$")
ax.axhspan(1, 4, color="tab:green", alpha=0.15)
ax.plot([0, 0], [1, 4], color="tab:green", lw=6, solid_capstyle="butt")
for a, b in [(-2, -1), (1, 2)]:
    ax.plot([a, b], [0, 0], color="tab:purple", lw=6, solid_capstyle="butt")
    ax.plot([a, b], [0, 0], "o", mfc="white", mec="tab:purple", ms=8, mew=2)
ax.plot([0, 0], [1, 4], "o", mfc="white", mec="tab:green", ms=8, mew=2)
for v in [-2, -1, 1, 2]:
    ax.plot([v, v], [0, v**2], ":", color="gray")
ax.axhline(0, color="gray", lw=0.8)
ax.axvline(0, color="gray", lw=0.8)
ax.set_title("$f^{-1}((1,4)) = (-2,-1)\\cup(1,2)$  (open)", fontsize=12)
ax.set_xlim(-2.7, 2.7)
ax.set_ylim(-0.5, 6.5)
ax.legend(loc="upper center")


def step(ax, lo, hi, title, pre, closed_end):
    ax.plot([-3.5, 1], [1, 1], color="tab:blue", lw=2.5)
    ax.plot([1], [1], "o", color="tab:blue", ms=8)
    ax.plot([1, 4], [2, 2], color="tab:blue", lw=2.5)
    ax.plot([1], [2], "o", mfc="white", mec="tab:blue", ms=8, mew=2)
    ax.axhspan(lo, hi, color="tab:green", alpha=0.15)
    ax.plot([pre[0], pre[1]], [0, 0], color="tab:purple", lw=6, solid_capstyle="butt")
    if closed_end:
        ax.plot([pre[1]], [0], "o", color="tab:purple", ms=9)
    ax.axhline(0, color="gray", lw=0.8)
    ax.axvline(0, color="gray", lw=0.8)
    ax.set_xlim(-3.5, 4)
    ax.set_ylim(-0.6, 3)
    ax.set_title(title, fontsize=12)
    ax.text(2.0, 1.0, "$g(x)=1,\\ x\\leq 1$\n$g(x)=2,\\ x>1$", fontsize=10)


step(axs[1], 0.5, 2.5, "$g^{-1}((1/2, 5/2)) = \\mathbb{R}$  (open)", (-3.5, 4), False)
step(axs[2], 0.5, 1.5, "$g^{-1}((1/2, 3/2)) = (-\\infty, 1]$  (NOT open)", (-3.5, 1), True)
axs[2].annotate("closed end at 1:\nno interval around 1\ninside the preimage",
                xy=(1, 0), xytext=(1.6, -0.5), fontsize=9, color="tab:red",
                arrowprops=dict(arrowstyle="->", color="tab:red"))
fig.tight_layout()
fig.savefig(os.path.join(HERE, "preimages.png"), dpi=130)
