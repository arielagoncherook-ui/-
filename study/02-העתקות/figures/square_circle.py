"""Lecture 2: homeomorphism between the boundary of a square and a circle by central projection from c."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(1, 2, figsize=(12, 6))
R = 1.6
c = np.array([0.25, -0.15])  # an interior point of the square, not the center


def hit_square(c, d):
    """first t>0 with c + t d on the boundary of [-1,1]^2 (c inside)."""
    ts = []
    for i in range(2):
        if d[i] > 0:
            ts.append((1 - c[i]) / d[i])
        if d[i] < 0:
            ts.append((-1 - c[i]) / d[i])
    return c + min(ts) * d


def hit_circle(c, d):
    """t>0 with |c + t d| = R."""
    a = d @ d
    b = 2 * c @ d
    cc = c @ c - R**2
    t = (-b + np.sqrt(b * b - 4 * a * cc)) / (2 * a)
    return c + t * d


titles = ["f : square -> circle : ray from $c$ through $a$ hits the circle at $f(a)$",
          "$f^{-1}$ : an open arc $U$ of the circle pulls back to an open arc"]
for ax, title in zip(axs, titles):
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(R * np.cos(th), R * np.sin(th), "k", lw=2)
    ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], "k", lw=2)
    ax.plot(*c, "ko", ms=6)
    ax.text(c[0] - 0.15, c[1] - 0.15, "$c$", fontsize=13)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=11)

ax = axs[0]
for ang, name, col in [(1.75, "a", "tab:red"), (3.3, "b", "tab:blue"), (0.5, "q", "tab:purple")]:
    d = np.array([np.cos(ang), np.sin(ang)])
    p = hit_square(c, d)
    y = hit_circle(c, d)
    ax.plot([c[0], y[0]], [c[1], y[1]], color=col, lw=1.5)
    ax.plot(*p, "o", color=col, ms=7)
    ax.plot(*y, "o", color=col, ms=7)
    ax.text(p[0] + 0.05, p[1] + 0.08, f"${name}$", fontsize=13, color=col)
    ax.text(y[0] + 0.06, y[1] + 0.06, f"$f({name})$", fontsize=12, color=col)

ax = axs[1]
angs = np.linspace(-1.2, -0.4, 60)
arc = np.array([hit_circle(c, np.array([np.cos(a), np.sin(a)])) for a in angs])
sq = np.array([hit_square(c, np.array([np.cos(a), np.sin(a)])) for a in angs])
ax.fill(np.r_[c[0], arc[:, 0]], np.r_[c[1], arc[:, 1]], color="tab:green", alpha=0.15)
ax.plot(arc[:, 0], arc[:, 1], color="tab:green", lw=5, label="open arc $U$ of the circle")
ax.plot(sq[:, 0], sq[:, 1], color="tab:orange", lw=5, label="$f^{-1}(U)$: open arc of the square")
ax.legend(loc="lower left", fontsize=10)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "square_circle.png"), dpi=130)
