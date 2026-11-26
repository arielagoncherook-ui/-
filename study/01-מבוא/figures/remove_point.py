"""הוצאת נקודה: מעגל נשאר חתיכה אחת, שמינייה מתפרקת לשתיים."""
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BLUE, ORANGE, RED, GRAY = "#2563eb", "#ea580c", "#dc2626", "#9ca3af"
LW = 3.5
EPS = 0.32  # רווח סביב הנקודה שהוצאה


def hole(ax, x, y):
    ax.plot(x, y, "o", ms=11, mfc="white", mec=RED, mew=2.2, zorder=5)


def bent_arc(k):
    """קשת באורך 2π עם עקמומיות k. k=1 מעגל בלי נקודה למעלה, k→0 קטע ישר."""
    s = np.linspace(-np.pi + EPS, np.pi - EPS, 400)
    if k < 1e-6:
        return s, np.zeros_like(s)
    return np.sin(k * s) / k, (1 - np.cos(k * s)) / k


fig, axes = plt.subplots(2, 4, figsize=(14, 6.6))
for ax in axes.flat:
    ax.set_aspect("equal")
    ax.axis("off")

# ---- שורה 1: מעגל ----
t = np.linspace(0, 2 * np.pi, 400)
ax = axes[0, 0]
ax.plot(np.sin(t), 1 - np.cos(t), color=GRAY, lw=LW)
ax.plot(0, 2, "o", ms=11, color=RED, zorder=5)
ax.set_title("(1) circle, pick a point", fontsize=12)

for ax, k, title in [(axes[0, 1], 1.0, "(2) remove it"),
                     (axes[0, 2], 0.45, "(3) open it up..."),
                     (axes[0, 3], 0.0, "(4) ...it is one segment")]:
    x, y = bent_arc(k)
    ax.plot(x, y, color=BLUE, lw=LW)
    hole(ax, x[0], y[0])
    hole(ax, x[-1], y[-1])
    ax.set_title(title, fontsize=12)
axes[0, 3].text(0, -0.9, "1 piece", ha="center", fontsize=15, color=BLUE, weight="bold")

for ax in axes[0]:
    ax.set_xlim(-3.6, 3.6)
    ax.set_ylim(-1.3, 2.5)

# ---- שורה 2: שמינייה ----
ax = axes[1, 0]
for cx in (-1, 1):
    ax.plot(cx + np.cos(t), np.sin(t), color=GRAY, lw=LW)
ax.plot(0, 0, "o", ms=11, color=RED, zorder=5)
ax.set_title("(1) figure 8, pick the junction", fontsize=12)

ax = axes[1, 1]
u = np.linspace(EPS, 2 * np.pi - EPS, 400)
ax.plot(-1 + np.cos(u), np.sin(u), color=BLUE, lw=LW)        # לולאה שמאלית
ax.plot(1 - np.cos(u), np.sin(u), color=ORANGE, lw=LW)       # לולאה ימנית
hole(ax, 0, 0)
ax.set_title("(2) remove it", fontsize=12)

ax = axes[1, 2]
x, y = bent_arc(0.0)
ax.plot(x * 0.45, y + 0.6, color=BLUE, lw=LW)
ax.plot(x * 0.45, y - 0.6, color=ORANGE, lw=LW)
for yy in (0.6, -0.6):
    hole(ax, x[0] * 0.45, yy)
    hole(ax, x[-1] * 0.45, yy)
ax.set_title("(3) open each loop", fontsize=12)
ax.text(0, -1.45, "2 pieces", ha="center", fontsize=15, color="#111827", weight="bold")

for ax in axes[1, :3]:
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-1.8, 1.4)

ax = axes[1, 3]
ax.text(0.5, 0.5, "circle minus ANY point: 1 piece\n"
                  "figure 8 minus junction: 2 pieces\n\n"
                  "=> no point of the circle can play\n"
                  "     the role of the junction\n"
                  "=> circle and 8 are NOT equivalent",
        ha="center", va="center", fontsize=11.5, family="monospace",
        bbox=dict(boxstyle="round,pad=0.6", fc="#f3f4f6", ec=GRAY))

fig.tight_layout()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=130, facecolor="white")
print(out)
