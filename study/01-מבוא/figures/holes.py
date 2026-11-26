"""מה זה חור: מבחן הגומייה. לולאה שאפשר לכווץ לנקודה = אין חור; לולאה שנתקעת = חור."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge
from pathlib import Path

FILL, EDGE, RED, GREEN = "#bfdbfe", "#1e3a8a", "#dc2626", "#16a34a"
t = np.linspace(0, 2 * np.pi, 300)

fig, axes = plt.subplots(1, 4, figsize=(15, 4.4))
for ax in axes:
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-2.3, 2.3); ax.set_ylim(-1.6, 1.6)

# 1. דיסק מלא: הגומייה מתכווצת
ax = axes[0]
ax.add_patch(Circle((0, 0), 1.3, fc=FILL, ec=EDGE, lw=2))
for r, a in [(0.9, 1), (0.55, 0.6), (0.25, 0.35)]:
    ax.plot(r * np.cos(t), r * np.sin(t), color=GREEN, lw=2.5, alpha=a, ls="-" if r == 0.9 else "--")
ax.plot(0, 0, "o", color=GREEN, ms=6)
ax.set_title("filled disk\nband shrinks to a point\n=> 0 holes", fontsize=12)

# 2. טבעת: הגומייה נתקעת סביב החור
ax = axes[1]
ax.add_patch(Wedge((0, 0), 1.3, 0, 360, width=0.75, fc=FILL, ec=EDGE, lw=2))
ax.plot(0.9 * np.cos(t), 0.9 * np.sin(t), color=RED, lw=3)
ax.text(0, 0, "empty", ha="center", va="center", fontsize=10, color="#6b7280")
ax.set_title("ring (annulus)\nband gets stuck around the gap\n=> 1 hole", fontsize=12)

# 3. מעגל (רק הקו)
ax = axes[2]
ax.plot(1.1 * np.cos(t), 1.1 * np.sin(t), color=EDGE, lw=2.5)
ax.plot(1.1 * np.cos(t), 1.1 * np.sin(t), color=RED, lw=6, alpha=0.35)
ax.set_title("circle (just the line)\nthe band IS the circle, can't shrink\n=> 1 hole", fontsize=12)

# 4. שמינייה
ax = axes[3]
for cx, col in [(-0.9, RED), (0.9, "#ea580c")]:
    ax.plot(cx + 0.9 * np.cos(t), 0.9 * np.sin(t), color=EDGE, lw=2.5)
    ax.plot(cx + 0.9 * np.cos(t), 0.9 * np.sin(t), color=col, lw=6, alpha=0.35)
ax.set_title("figure 8\ntwo bands, each stuck on its own gap\n=> 2 holes", fontsize=12)

fig.tight_layout()
out = Path(__file__).with_suffix(".png")
fig.savefig(out, dpi=110, facecolor="white")
print(out)
