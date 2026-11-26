"""הוכחה ש-C ו-O לא שקולות: מוציאים נקודה מתאימה משתיהן ומשווים את מספר החתיכות."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from pathlib import Path

BLUE, ORANGE, RED, GRAY, GREEN = "#2563eb", "#ea580c", "#dc2626", "#9ca3af", "#16a34a"
LW = 4
GAP = 0.22


def hole(ax, x, y):
    ax.plot(x, y, "o", ms=12, mfc="white", mec=RED, mew=2.4, zorder=5)


fig, axes = plt.subplots(2, 2, figsize=(10, 8.6))
for ax in axes.flat:
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.7, 1.7)

a0, a1 = np.radians(45), np.radians(315)   # האות C: קשת מ-45° עד 315°
mid = np.pi                                # הנקודה האמצעית של C (משמאל)
hx = (np.cos(np.radians(20)), np.sin(np.radians(20)))  # לאן היא "נוסעת" ב-O (סתם דוגמה)

# --- למעלה משמאל: C עם הנקודה האמצעית x ---
ax = axes[0, 0]
t = np.linspace(a0, a1, 400)
ax.plot(np.cos(t), np.sin(t), color=GRAY, lw=LW)
ax.plot(np.cos(mid), np.sin(mid), "o", ms=12, color=RED, zorder=5)
ax.text(np.cos(mid) - 0.25, 0, "x", fontsize=18, color=RED, ha="right", va="center")
ax.set_title("C", fontsize=20, weight="bold")

# --- למעלה מימין: O עם הנקודה h(x) ---
ax = axes[0, 1]
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.cos(t), np.sin(t), color=GRAY, lw=LW)
ax.plot(*hx, "o", ms=12, color=RED, zorder=5)
ax.text(hx[0] + 0.2, hx[1] + 0.05, "h(x)", fontsize=16, color=RED, va="center")
ax.set_title("O", fontsize=20, weight="bold")

# --- למטה משמאל: C בלי x -> 2 חתיכות ---
ax = axes[1, 0]
t1 = np.linspace(a0, mid - GAP, 200)
t2 = np.linspace(mid + GAP, a1, 200)
ax.plot(np.cos(t1), np.sin(t1), color=BLUE, lw=LW)
ax.plot(np.cos(t2), np.sin(t2), color=ORANGE, lw=LW)
hole(ax, np.cos(mid), np.sin(mid))
ax.set_title("C without x:  2 pieces", fontsize=15, weight="bold")

# --- למטה מימין: O בלי h(x) -> חתיכה 1 ---
ax = axes[1, 1]
ang = np.radians(20)
t = np.linspace(ang + GAP, ang + 2 * np.pi - GAP, 400)
ax.plot(np.cos(t), np.sin(t), color=BLUE, lw=LW)
hole(ax, *hx)
ax.set_title("O without h(x):  1 piece", fontsize=15, weight="bold")

# --- חיצים ---
def arrow(p, q, text, color, rad=0.0):
    fig.add_artist(FancyArrowPatch(p, q, transform=fig.transFigure, arrowstyle="-|>",
                                   mutation_scale=28, lw=2.5, color=color,
                                   connectionstyle=f"arc3,rad={rad}"))
    fig.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 0.025, text, ha="center",
             fontsize=13, color=color, weight="bold")

arrow((0.40, 0.76), (0.60, 0.76), "suppose h: C -> O exists", GREEN)
arrow((0.25, 0.56), (0.25, 0.48), "", GRAY)
arrow((0.75, 0.56), (0.75, 0.48), "", GRAY)
fig.text(0.5, 0.26, "h still matches the leftovers\n=> same number of pieces\n=> 2 = 1 ???",
         ha="center", va="center", fontsize=10.5, color=RED, weight="bold",
         bbox=dict(boxstyle="round,pad=0.5", fc="#fef2f2", ec=RED))

fig.tight_layout(rect=(0, 0, 1, 0.97))
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=120, facecolor="white")
print(out)
