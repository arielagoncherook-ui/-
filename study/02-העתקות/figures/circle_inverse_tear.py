"""Why g^{-1} is not continuous for g(t) = (cos t, sin t) on [0, 2pi).

Top row: the witness. U = [0, pi/2) is open in [0, 2pi), but g(U) is not open
in the circle: every small arc around (1,0) leaks below the x-axis.
Bottom row: the tearing. Two points on the circle that are very close to (1,0),
one just above and one just below, are sent by g^{-1} to opposite ends of [0, 2pi).
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

BLUE = "#1f6fd1"
RED = "#d1361f"
GREEN = "#1a9a4a"
GREY = "#888888"
TWO_PI = 2 * np.pi

fig, axes = plt.subplots(2, 2, figsize=(12, 10.5),
                         gridspec_kw={"width_ratios": [1.25, 1]})


def draw_interval(ax):
    ax.plot([0, TWO_PI], [0, 0], color=GREY, lw=3, zorder=1)
    ax.plot(0, 0, "o", ms=11, color=GREY, zorder=2)                 # 0 included
    ax.plot(TWO_PI, 0, "o", ms=11, mfc="white", mec=GREY, mew=2, zorder=2)  # 2pi excluded
    for v, lab in [(0, "0"), (np.pi / 2, r"$\pi/2$"), (np.pi, r"$\pi$"),
                   (3 * np.pi / 2, r"$3\pi/2$"), (TWO_PI, r"$2\pi$")]:
        ax.plot([v, v], [-0.08, 0.08], color="k", lw=1)
        ax.text(v, -0.28, lab, ha="center", fontsize=13)
    ax.set_xlim(-0.8, TWO_PI + 0.8)
    ax.set_ylim(-1.2, 1.2)
    ax.axis("off")


def draw_circle(ax):
    th = np.linspace(0, TWO_PI, 400)
    ax.plot(np.cos(th), np.sin(th), color=GREY, lw=3, zorder=1)
    ax.axhline(0, color="k", lw=0.6, ls=":")
    ax.axvline(0, color="k", lw=0.6, ls=":")
    ax.set_xlim(-1.5, 1.8)
    ax.set_ylim(-1.5, 1.5)
    ax.set_aspect("equal")
    ax.axis("off")


# ---------------- Top left: U in the interval ----------------
ax = axes[0, 0]
draw_interval(ax)
ax.plot([0, np.pi / 2], [0, 0], color=BLUE, lw=7, zorder=3)
ax.plot(0, 0, "o", ms=12, color=BLUE, zorder=4)
ax.plot(np.pi / 2, 0, "o", ms=12, mfc="white", mec=BLUE, mew=2.5, zorder=4)
ax.text(np.pi / 4, 0.25, r"$U=[0,\pi/2)$", color=BLUE, ha="center", fontsize=15)
# points near 2pi
near = TWO_PI - np.array([0.12, 0.25, 0.38])
ax.plot(near, [0] * 3, "o", ms=8, color=RED, zorder=4)
ax.text(TWO_PI - 0.3, 0.25, r"$t$ close to $2\pi$" + "\n(NOT in U)", color=RED,
        ha="center", fontsize=12)
ax.text(np.pi, 0.85, "Domain: [0, 2π)", ha="center", fontsize=15, weight="bold")
ax.text(np.pi, -0.75,
        "U is OPEN in [0, 2π):\nnothing lies to the left of 0 inside [0, 2π)",
        ha="center", fontsize=12, color=BLUE)

# ---------------- Top right: g(U) on the circle ----------------
ax = axes[0, 1]
draw_circle(ax)
th = np.linspace(0, np.pi / 2, 100)
ax.plot(np.cos(th), np.sin(th), color=BLUE, lw=7, zorder=3)
ax.plot(1, 0, "o", ms=12, color=BLUE, zorder=5)
ax.plot(0, 1, "o", ms=12, mfc="white", mec=BLUE, mew=2.5, zorder=5)
ax.text(0.85, 0.85, r"$g(U)$", color=BLUE, fontsize=15)
# images of points near 2pi
ax.plot(np.cos(near), np.sin(near), "o", ms=8, color=RED, zorder=5)
ax.add_patch(Circle((1, 0), 0.42, fill=False, ls="--", lw=2, color=GREEN, zorder=4))
ax.text(1.12, -0.62, "any small ball\naround (1,0)", color=GREEN, fontsize=11)
ax.text(0.25, -0.62, "red points:\nin the ball,\nNOT in g(U)", color=RED, fontsize=11,
        ha="center")
ax.text(1.1, 0.12, "(1,0)", fontsize=12)
ax.text(0.15, 1.35, "Codomain: circle", ha="center", fontsize=15, weight="bold")
ax.text(0.15, -1.45, "g(U) is NOT open: (1,0) is not an interior point",
        ha="center", fontsize=12, color=GREEN)

# ---------------- Bottom right: two close points on the circle ----------------
ax = axes[1, 1]
draw_circle(ax)
eps = 0.18
pa = (np.cos(eps), np.sin(eps))           # just above (1,0)
pb = (np.cos(-eps), np.sin(-eps))         # just below (1,0)
ax.plot(*pa, "o", ms=13, color=BLUE, zorder=5)
ax.plot(*pb, "o", ms=13, color=RED, zorder=5)
ax.text(pa[0] + 0.1, pa[1] + 0.05, "A (just above)", color=BLUE, fontsize=12)
ax.text(pb[0] + 0.1, pb[1] - 0.17, "B (just below)", color=RED, fontsize=12)
ax.text(0.15, 1.35, "A and B are VERY CLOSE", ha="center", fontsize=15, weight="bold")
ax.text(0.15, -1.45, r"$\longleftarrow$ apply $g^{-1}$ (take the angle)",
        ha="center", fontsize=13)

# ---------------- Bottom left: their preimages are far apart ----------------
ax = axes[1, 0]
draw_interval(ax)
ax.plot(eps, 0, "o", ms=13, color=BLUE, zorder=5)
ax.plot(TWO_PI - eps, 0, "o", ms=13, color=RED, zorder=5)
ax.text(eps, 0.25, r"$g^{-1}(A)\approx 0.18$", color=BLUE, ha="center", fontsize=13)
ax.text(TWO_PI - eps, 0.25, r"$g^{-1}(B)\approx 6.1$", color=RED, ha="center",
        fontsize=13)
arr = FancyArrowPatch((eps + 0.2, 0.55), (TWO_PI - eps - 0.2, 0.55),
                      arrowstyle="<->", mutation_scale=20, lw=2, color="k")
ax.add_patch(arr)
ax.text(np.pi, 0.68, "FAR APART (distance ≈ 2π)", ha="center", fontsize=13)
ax.text(np.pi, -0.75,
        "Close points went to far points:\ng⁻¹ TEARS the circle open at (1,0) → not continuous",
        ha="center", fontsize=12.5, weight="bold")

fig.suptitle("Why the inverse of  g(t) = (cos t, sin t)  on [0, 2π)  is not continuous",
             fontsize=16, weight="bold")
axes[0, 0].set_title("1. The witness: an open set U ...", fontsize=13, loc="left")
axes[0, 1].set_title("... whose image g(U) is not open", fontsize=13, loc="left")
axes[1, 1].set_title("2. The tearing: start on the circle ...", fontsize=13, loc="left")
axes[1, 0].set_title("... and land at opposite ends", fontsize=13, loc="left")
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig(__file__.replace(".py", ".png"), dpi=130)
