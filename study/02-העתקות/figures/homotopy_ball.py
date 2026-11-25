"""Lecture 2 / book Def 1.19: H(x,t)=(1-t)x contracts the disk to the origin (codomain R^2).
Contrast: inside S^1 the same formula leaves the circle."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(1, 6, figsize=(18, 3.6))
th = np.linspace(0, 2 * np.pi, 200)
for ax, t in zip(axs[:5], [0, 0.25, 0.5, 0.75, 1]):
    ax.plot(np.cos(th), np.sin(th), color="lightgray", lw=1, ls="--")
    r = 1 - t
    if r > 0:
        ax.fill(r * np.cos(th), r * np.sin(th), color="tab:blue", alpha=0.3)
        ax.plot(r * np.cos(th), r * np.sin(th), color="tab:blue", lw=2)
        ax.plot(*(r * np.array([0.6, 0.5])), "ro", ms=5)
    else:
        ax.plot(0, 0, "o", color="tab:blue", ms=7)
    ax.plot(0, 0, "k+", ms=8)
    ax.set_title(f"$H(\\cdot,{t:g})=({1 - t:g})\\,I$", fontsize=12)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
axs[0].set_title("$t=0$: $H(\\cdot,0)=I$", fontsize=12)
axs[4].set_title("$t=1$: $H(\\cdot,1)=h\\equiv 0$", fontsize=12)

ax = axs[5]
ax.plot(np.cos(th), np.sin(th), "k", lw=2)
ax.plot(0.5 * np.cos(th), 0.5 * np.sin(th), color="tab:red", lw=1.5, ls=":")
ax.text(0, 0, "NOT in $\\mathbb{S}^1$", ha="center", va="center", color="tab:red", fontsize=10)
ax.set_title("codomain $\\mathbb{S}^1$: $(1-t)x$ leaves $\\mathbb{S}^1$", fontsize=11)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xlim(-1.1, 1.1)
ax.set_ylim(-1.1, 1.1)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "homotopy_ball.png"), dpi=120)
