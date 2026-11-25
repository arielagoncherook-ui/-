"""Lecture 2, exercise 4: g(t)=(cos t, sin t), [0,2pi) -> S^1 is a continuous bijection whose inverse is not continuous."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(1, 2, figsize=(13, 5), gridspec_kw={"width_ratios": [1.3, 1]})
ax = axs[0]
ax.plot([0, 2 * np.pi], [0, 0], color="k", lw=3)
ax.plot([0], [0], "ko", ms=9)
ax.plot([2 * np.pi], [0], "o", mfc="white", mec="k", ms=9, mew=2)
ax.plot([0, np.pi / 2], [0, 0], color="tab:green", lw=7)
ax.plot([np.pi / 2], [0], "o", mfc="white", mec="tab:green", ms=9, mew=2)
ax.text(0, -0.25, "0", ha="center")
ax.text(np.pi / 2, -0.25, "$\\pi/2$", ha="center")
ax.text(2 * np.pi, -0.25, "$2\\pi$", ha="center")
ax.text(0.3, 0.2, "$U=[0,\\pi/2)=(-1,\\pi/2)\\cap[0,2\\pi)$\nopen in $[0,2\\pi)$", color="tab:green", fontsize=11)
ax.plot([2 * np.pi - 0.5, 2 * np.pi], [0, 0], color="tab:red", lw=4, alpha=0.6)
ax.text(2 * np.pi - 1.6, -0.45, "points near $2\\pi$", color="tab:red", fontsize=10)
ax.set_xlim(-0.5, 7)
ax.set_ylim(-0.8, 0.8)
ax.axis("off")
ax.set_title("domain $[0,2\\pi)$")

ax = axs[1]
th = np.linspace(0, 2 * np.pi, 300)
ax.plot(np.cos(th), np.sin(th), "k", lw=2)
a = np.linspace(0, np.pi / 2, 100)
ax.plot(np.cos(a), np.sin(a), color="tab:green", lw=7)
b = np.linspace(2 * np.pi - 0.5, 2 * np.pi, 50)
ax.plot(np.cos(b), np.sin(b), color="tab:red", lw=4, alpha=0.6)
ax.plot(1, 0, "ko", ms=9)
ax.text(1.08, 0.05, "$(1,0)=g(0)$", fontsize=11)
ax.add_patch(plt.Circle((1, 0), 0.25, fill=False, ls="--", color="tab:blue", lw=1.5))
ax.text(-0.85, -0.45, "every neighborhood of $(1,0)$\nmeets red points,\nwhich are NOT in $g(U)$",
        fontsize=10, color="tab:blue")
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.3, 2.1)
ax.set_title("$g(U)=(g^{-1})^{-1}(U)$ is not open in $\\mathbb{S}^1$")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "circle_wrap.png"), dpi=130)
