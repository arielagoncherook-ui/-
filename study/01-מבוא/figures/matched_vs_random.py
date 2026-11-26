"""למה מוציאים את h(x) ולא נקודה רנדומלית: C ו-I כן שקולות, ונקודה רנדומלית 'מוכיחה' בטעות שלא."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from pathlib import Path

RED, GREEN, GRAY = "#dc2626", "#16a34a", "#9ca3af"
CMAP = plt.get_cmap("turbo")
s = np.linspace(0, 1, 600)                  # פרמטר לאורך החוט; אותו צבע = אותה נקודה בעיוות
ang = np.radians(45 + 270 * s)              # C: קשת מ-45° עד 315°
C = np.c_[np.cos(ang), np.sin(ang)]
I = np.c_[np.zeros_like(s), 1.6 - 3.2 * s]  # I: קטע אנכי, אותו פרמטר


def draw(ax, P, mask=None):
    if mask is None:
        mask = np.ones(len(P), bool)
    pts = P.reshape(-1, 1, 2)
    segs = np.concatenate([pts[:-1], pts[1:]], axis=1)
    keep = mask[:-1] & mask[1:]
    lc = LineCollection(segs[keep], colors=CMAP(0.1 + 0.8 * s[:-1][keep]), lw=5)
    ax.add_collection(lc)


def hole(ax, p):
    ax.plot(*p, "o", ms=13, mfc="white", mec="black", mew=2.4, zorder=5)


fig, axes = plt.subplots(1, 3, figsize=(14, 5.6))
for ax in axes:
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.5, 2.9); ax.set_ylim(-2.7, 2.0)
OFF = np.array([2.0, 0])  # I מצוירת מימין ל-C
mid = len(s) // 2
gap = np.abs(s - 0.5) > 0.03
gap_end = s < 0.97

# (1) העיוות עצמו: C מתיישרת ל-I, הצבעים מראים לאן כל נקודה הולכת
ax = axes[0]
draw(ax, C); draw(ax, I + OFF)
ax.annotate("", xy=(1.75, 0), xytext=(1.15, 0),
            arrowprops=dict(arrowstyle="-|>", lw=2.5, color=GRAY, mutation_scale=25))
ax.text(1.45, 0.2, "h", ha="center", fontsize=17, color=GRAY, weight="bold")
ax.set_title("(1) C and I ARE equivalent\n(straighten C; same color = same point)", fontsize=12)

# (2) נכון: מוציאים x ואת h(x)
ax = axes[1]
draw(ax, C, gap); draw(ax, I + OFF, gap)
hole(ax, C[mid]); hole(ax, I[mid] + OFF)
ax.text(C[mid][0] - 0.2, 0, "x", fontsize=16, ha="right", va="center")
ax.text(2.25, 0, "h(x)", fontsize=15, va="center")
ax.set_title("(2) remove x and h(x)\n2 pieces = 2 pieces  (consistent)", fontsize=12, color=GREEN)

# (3) שגוי: מוציאים x ונקודה רנדומלית (קצה)
ax = axes[2]
draw(ax, C, gap); draw(ax, I + OFF, gap_end)
hole(ax, C[mid]); hole(ax, I[-1] + OFF)
ax.text(C[mid][0] - 0.2, 0, "x", fontsize=16, ha="right", va="center")
ax.text(2.25, I[-1][1], "random\npoint", fontsize=12, va="center")
ax.set_title("(3) remove x and a RANDOM point\n2 pieces vs 1 piece", fontsize=12, color=RED)
ax.text(0.7, -2.55, "'proves' C and I are NOT equivalent\n-- but they are! (panel 1)",
        ha="center", fontsize=11.5, color=RED, weight="bold")

fig.tight_layout()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=115, facecolor="white")
print(out)
