"""Exercise 4.1 (intervals on R) and exercise 5.5 (nerve = filled triangle u1u2u3 glued at u3 to hollow triangle u3u4u5)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
fig, axs = plt.subplots(1, 3, figsize=(17, 4.5))
ax = axs[0]
I = [(0, 2), (1, 3), (2, 4), (5, 6)]
cols = ["#e53935", "#1e88e5", "#43a047", "#fb8c00"]
for k, ((a, b), c) in enumerate(zip(I, cols)):
    ax.plot([a, b], [k * 0.3] * 2, color=c, lw=5)
    ax.plot([a, b], [k * 0.3] * 2, "|", color="k", ms=12)
    ax.text(b + 0.1, k * 0.3, f"U{k+1}=[{a},{b}]", va="center")
ax.axvline(2, color="k", ls=":")
ax.text(2.05, -0.3, "x=2 in U1∩U2∩U3")
ax.set_ylim(-0.5, 1.2); ax.set_xlim(-0.5, 7.5); ax.set_yticks([])
ax.set_title("Exercise 4.1: closed intervals on R")
ax = axs[1]
V = {1: (0, 0), 2: (1, 0), 3: (0.5, 0.85), 4: (2.2, 0.4)}
ax.fill(*zip(V[1], V[2], V[3]), color="#c5e1a5")
for u, v in [(1, 2), (1, 3), (2, 3)]:
    ax.plot(*zip(V[u], V[v]), "k-", lw=2)
for k, p in V.items():
    ax.plot(*p, "ko", ms=8)
    ax.annotate(f"u{k}", p, textcoords="offset points", xytext=(5, 5), fontsize=12)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.3, 2.6); ax.set_ylim(-0.3, 1.2)
ax.set_title("N(U): filled triangle + isolated u4\n≃ [0,4] ∪ [5,6] (2 contractible components)")
ax = axs[2]
V = {1: (0, 0.9), 2: (0, -0.1), 3: (0.9, 0.4), 4: (1.9, 1.0), 5: (1.9, -0.2)}
ax.fill(*zip(V[1], V[2], V[3]), color="#c5e1a5")
for u, v in [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5), (3, 5)]:
    ax.plot(*zip(V[u], V[v]), "k-", lw=2)
for k, p in V.items():
    ax.plot(*p, "ko", ms=8)
    ax.annotate(f"u{k}", p, textcoords="offset points", xytext=(5, 5), fontsize=12)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.4, 2.4); ax.set_ylim(-0.5, 1.3)
ax.set_title("Exercise 5.5: N(U) = filled u1u2u3 ∪ hollow u3u4u5\n≃ S^1")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "nerve_exercises.png"), dpi=130)
