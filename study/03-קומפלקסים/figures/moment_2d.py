"""Exercise 5.3(b): on the 2D moment curve y=x^2 the chords f(t0)f(t2) and f(t1)f(t3) always cross."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, ax = plt.subplots(figsize=(6.5, 5.5))
x = np.linspace(-0.3, 3.3, 200)
ax.plot(x, x**2, color="gray")
ts = [0, 1, 2, 3]
P = np.array([(s, s**2) for s in ts])
ax.plot(*P[[0, 2]].T, "b-", lw=2.5, label="f(t0)f(t2)")
ax.plot(*P[[1, 3]].T, "r-", lw=2.5, label="f(t1)f(t3)")
ax.plot(P[:, 0], P[:, 1], "ko", ms=8)
for i, p in enumerate(P):
    ax.annotate(f"f(t{i})", p, textcoords="offset points", xytext=(-35, 5))
# intersection: y=2x and y=4x-3 -> x=1.5
ax.plot(1.5, 3, "kx", ms=14, mew=3)
ax.annotate("crossing (1.5, 3)", (1.5, 3), textcoords="offset points", xytext=(8, -14))
ax.set_title("t=0,1,2,3 on y=x^2: the disjoint edges intersect\n(4 points in R^2 are always affinely dependent)")
ax.legend(); ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "moment_2d.png"), dpi=140)
