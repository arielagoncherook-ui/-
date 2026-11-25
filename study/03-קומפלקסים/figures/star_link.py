"""Book Figure 2.1(left) complex: St(a) (open star), closed star, Lk(a)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
P = dict(a=(0, 1), b=(1, 1.5), c=(2, 1), d=(1, 0.5), e=(1.5, -0.5), f=(0, 0))
E = ["ab", "ad", "af", "bc", "bd", "cd", "de", "df"]
fig, axs = plt.subplots(1, 4, figsize=(18, 4.8))


def base(ax, faint=True):
    for u, v in E:
        ax.plot(*zip(P[u], P[v]), color="lightgray" if faint else "k", lw=1.5)
    for k, p in P.items():
        ax.plot(*p, "o", color="lightgray" if faint else "k", ms=7)
        ax.annotate(k, p, textcoords="offset points", xytext=(5, 5), fontsize=12)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-0.4, 2.4); ax.set_ylim(-0.8, 1.9)


ax = axs[0]
base(ax, faint=False)
ax.fill(*zip(P["a"], P["b"], P["d"]), color="#ffcc80")
ax.set_title("K (book Fig. 2.1 left)\n6 vertices, 8 edges, 1 triangle")

ax = axs[1]
base(ax)
ax.fill(*zip(P["a"], P["b"], P["d"]), color="#ffcc80", alpha=0.8)
for u, v in ["ab", "ad", "af"]:
    ax.plot(*zip(P[u], P[v]), "r-", lw=3)
ax.plot(*P["a"], "ro", ms=9)
for k in "bdf":
    ax.plot(*P[k], "o", mfc="white", mec="r", ms=9)
ax.set_title("St(a) = {a, ab, ad, af, abd}\n(not closed: b, d, f, bd missing)")

ax = axs[2]
base(ax)
ax.fill(*zip(P["a"], P["b"], P["d"]), color="#ffcc80", alpha=0.8)
for u, v in ["ab", "ad", "af", "bd"]:
    ax.plot(*zip(P[u], P[v]), "b-", lw=3)
for k in "abdf":
    ax.plot(*P[k], "bo", ms=9)
ax.set_title("closed star = St(a) ∪ {b, d, f, bd}\n(smallest subcomplex containing St(a))")

ax = axs[3]
base(ax)
ax.plot(*zip(P["b"], P["d"]), "g-", lw=3.5)
for k in "bdf":
    ax.plot(*P[k], "go", ms=10)
ax.plot(*P["a"], "x", color="k", ms=10)
ax.set_title("Lk(a) = {b, d, f, bd}\n(closed-star simplices disjoint from a)")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "star_link.png"), dpi=130)
