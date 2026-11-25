"""Topologist's sine curve: connected but not path-connected (my example, not from the lecture)."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, ax = plt.subplots(figsize=(9, 4.5))
x = np.linspace(0.004, 1, 20000)
ax.plot(x, np.sin(1 / x), color="tab:blue", lw=0.8, label="$S=\\{(x,\\sin(1/x)) : 0<x\\leq 1\\}$")
ax.plot([0, 0], [-1, 1], color="tab:red", lw=3, label="$L=\\{0\\}\\times[-1,1]$")
ax.plot(0, 0, "ko")
ax.text(0.015, 0.05, "$a=(0,0)$", fontsize=11)
ax.plot(1, np.sin(1), "ko")
ax.text(0.85, np.sin(1) + 0.12, "$b=(1,\\sin 1)$", fontsize=11)
ax.set_title("$X=S\\cup L$: connected (since $L\\subseteq \\mathrm{Cl}\\,S$), but no path from $a$ to $b$")
ax.legend(loc="lower right", fontsize=10)
ax.set_xlim(-0.05, 1.08)
ax.set_ylim(-1.3, 1.4)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "sine_curve.png"), dpi=130)
