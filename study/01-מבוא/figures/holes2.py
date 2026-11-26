"""חורים: אותיות, ומבחן הנמלה (האם אפשר לברוח מהאזור הריק בלי לחצות את הצורה)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pathlib import Path

RED, GREEN, BLUE = "#dc2626", "#16a34a", "#2563eb"
fig = plt.figure(figsize=(14, 7.6))

# --- שורה עליונה: אותיות ---
ax = fig.add_axes([0, 0.52, 1, 0.46]); ax.axis("off")
ax.set_xlim(0, 8); ax.set_ylim(0, 1)
for i, (ch, n) in enumerate([("C", 0), ("L", 0), ("O", 1), ("D", 1), ("A", 1), ("P", 1), ("B", 2), ("8", 2)]):
    ax.text(i + 0.5, 0.55, ch, ha="center", va="center", fontsize=70, family="DejaVu Sans")
    ax.text(i + 0.5, 0.08, f"{n} hole{'s' if n != 1 else ''}", ha="center", fontsize=14,
            color=RED if n else "#6b7280", weight="bold")

# --- שורה תחתונה: מבחן הנמלה ---
t = np.linspace(0, 2 * np.pi, 13)[:-1]
P = np.c_[np.cos(t), np.sin(t)]
for k, (r, title, col) in enumerate([
        (0.0, "points only: ant walks out between them\n=> nothing encloses the middle => 0 holes", GREEN),
        (0.18, "small balls: still gaps, ant escapes\n=> 0 holes", GREEN),
        (0.32, "balls touch all around: ant is TRAPPED\n=> the middle is enclosed => 1 hole", RED)]):
    ax = fig.add_axes([0.02 + k * 0.33, 0.0, 0.3, 0.5]); ax.axis("off"); ax.set_aspect("equal")
    ax.set_xlim(-1.9, 1.9); ax.set_ylim(-1.5, 1.5)
    for p in P:
        if r:
            ax.add_patch(Circle(p, r, fc=BLUE, alpha=0.3, ec="none"))
        ax.plot(*p, "ko", ms=4)
    ax.plot(0, 0, marker="$✱$", ms=14, color="#7c2d12")       # הנמלה
    if col == GREEN:
        ang = np.pi / 12                                              # עוברת בין שתי נקודות
        ax.annotate("", xy=(1.7 * np.cos(ang), 1.7 * np.sin(ang)), xytext=(0.15, 0.04),
                    arrowprops=dict(arrowstyle="-|>", lw=2.2, color=GREEN, mutation_scale=20))
    else:
        ax.annotate("", xy=(0.62, 0.17), xytext=(0.15, 0.04),
                    arrowprops=dict(arrowstyle="-|>", lw=2.2, color=RED, mutation_scale=20))
        ax.plot(0.68, 0.18, "x", color=RED, ms=14, mew=3)
    ax.set_title(title, fontsize=11.5, color=col)

out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=105, facecolor="white")
print(out)
