"""Exercise 5.1: overlapping triangles abc, def violate the intersection rule; fix by adding g=(1.5,1) and subdividing."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
P = dict(a=(0, 0), b=(2, 0), c=(1, 2), d=(1, 0), e=(3, 0), f=(2, 2), g=(1.5, 1))
fig, axs = plt.subplots(1, 2, figsize=(13, 5))
ax = axs[0]
for tri, col in [("abc", "#ffcc80"), ("def", "#90caf9")]:
    pts = [P[x] for x in tri]
    ax.fill(*zip(*pts), color=col, alpha=0.55)
    xs, ys = zip(*(pts + [pts[0]]))
    ax.plot(xs, ys, "k-", lw=2)
ax.fill(*zip(P["d"], P["b"], P["g"]), color="#e57373", alpha=0.9, hatch="//")
for k in "abcdef":
    ax.plot(*P[k], "ko", ms=7)
    ax.annotate(k, P[k], textcoords="offset points", xytext=(4, 5), fontsize=12)
ax.plot(*P["g"], "rs", ms=7)
ax.annotate("g=(1.5,1)", P["g"], textcoords="offset points", xytext=(6, 0), color="darkred")
ax.set_title("(a) σ1 ∩ σ2 = conv{d,b,g} (red): not a face of either", color="darkred")
ax.set_aspect("equal"); ax.axis("off")
ax = axs[1]
tris = ["dbg", "adc", "dgc", "bef", "bgf"]
cols = ["#e57373", "#ffcc80", "#ffe0b2", "#90caf9", "#bbdefb"]
for t, col in zip(tris, cols):
    pts = [P[x] for x in t]
    ax.fill(*zip(*pts), color=col)
    xs, ys = zip(*(pts + [pts[0]]))
    ax.plot(xs, ys, "k-", lw=1.8)
    cx = sum(p[0] for p in pts) / 3
    cy = sum(p[1] for p in pts) / 3
    ax.text(cx, cy, t, ha="center", va="center", fontsize=10)
for k in "abcdefg":
    ax.plot(*P[k], "ko", ms=7)
    ax.annotate(k, P[k], textcoords="offset points", xytext=(4, 5), fontsize=12)
ax.set_title("(b) C': 5 triangles meeting only along whole common faces")
ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "ex51_subdivision.png"), dpi=140)
