"""Lecture 2: f(x) = x/(1-|x|) is a homeomorphism (-1,1) -> R."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(1, 2, figsize=(13, 5))
ax = axs[0]
x = np.linspace(-0.93, 0.93, 400)
ax.plot(x, x / (1 - np.abs(x)), "k", lw=2, label="$f(x)=x/(1-|x|)$")
for v in [-1, 1]:
    ax.axvline(v, ls="--", color="gray")
ax.axhline(0, color="gray", lw=0.8)
ax.axvline(0, color="gray", lw=0.8)
for p in [0.5, 0.75, -0.5]:
    ax.plot(p, p / (1 - abs(p)), "o", color="tab:red")
    ax.text(p + 0.03, p / (1 - abs(p)) - 0.6, f"$f({p:g})={p / (1 - abs(p)):g}$", fontsize=10, color="tab:red")
ax.set_ylim(-8, 8)
ax.set_xlim(-1.1, 1.1)
ax.legend(loc="upper left")
ax.set_title("continuous, strictly increasing, $\\to\\pm\\infty$ at $\\pm1$")

ax = axs[1]
ax.plot([-1, 1], [1, 1], color="tab:blue", lw=4)
ax.plot([-1, 1], [1, 1], "o", mfc="white", mec="tab:blue", ms=9, mew=2)
ax.plot([-5, 5], [0, 0], color="tab:green", lw=4)
ax.text(-1.4, 1, "$(-1,1)$", fontsize=13, ha="right", va="center")
ax.text(-5.3, 0, "$\\mathbb{R}$", fontsize=13, ha="right", va="center")
for p in [-0.75, -0.5, 0, 0.5, 0.75, 0.8]:
    q = p / (1 - abs(p))
    ax.annotate("", xy=(q, 0.05), xytext=(p, 0.95), arrowprops=dict(arrowstyle="->", color="gray"))
    ax.text(p, 1.1, f"{p:g}", ha="center", fontsize=9)
    ax.text(q, -0.18, f"{q:g}", ha="center", fontsize=9)
ax.set_ylim(-0.5, 1.4)
ax.set_xlim(-6, 5.5)
ax.axis("off")
ax.set_title("points near $\\pm1$ are sent far away")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "interval_to_R.png"), dpi=130)
