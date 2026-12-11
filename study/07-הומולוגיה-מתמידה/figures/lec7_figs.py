"""Lecture 7 figures: filtrations of the 9- and 14-simplex examples, their
barcodes/diagrams (computed here by the reduction algorithm), and Cech vs Rips."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
FILL = "#9ecbff"
POS_C, NEG_C = "crimson", "royalblue"


# ---------- persistence by column reduction (Z2) ----------
def reduce(simplices):
    idx = {frozenset(s): k + 1 for k, s in enumerate(simplices)}
    cols = []
    for s in simplices:
        if len(s) == 1:
            cols.append(set())
        else:
            cols.append({idx[frozenset(f)] for f in
                         [tuple(x for x in s if x != v) for v in s]})
    lowinv = {}
    pairs = []
    for j, c in enumerate(cols, start=1):
        while c and max(c) in lowinv:
            c ^= cols[lowinv[max(c)] - 1]
        if c:
            lowinv[max(c)] = j
            pairs.append((max(c), j))
    paired = {i for p in pairs for i in p}
    ess = [k for k in range(1, len(simplices) + 1) if k not in paired]
    return pairs, ess


def dims(simplices):
    return {k + 1: len(s) - 1 for k, s in enumerate(simplices)}


def bars(simplices):
    pairs, ess = reduce(simplices)
    d = dims(simplices)
    out = {}
    for i, j in pairs:
        out.setdefault(d[i], []).append((i, j))
    for i in ess:
        out.setdefault(d[i], []).append((i, np.inf))
    for k in out:
        out[k].sort()
    return out, pairs, ess


EX9 = [(1,), (2,), (3,), (2, 3), (1, 3), (1, 2), (1, 2, 3), (8,), (2, 8)]
EX14 = [(1,), (2,), (3,), (4,), (5,), (4, 5), (1, 5), (1, 2), (2, 3), (3, 4), (1, 3),
        (1, 2, 3), (1, 4), (1, 4, 5)]

b9, p9, e9 = bars(EX9)
b14, p14, e14 = bars(EX14)
print("ex9 pairs", p9, "unpaired", e9, b9)
print("ex14 pairs", p14, "unpaired", e14, b14)


def draw_complex(ax, pos, simplices, upto, labels, newest=None, title=""):
    for k, s in enumerate(simplices[:upto], start=1):
        if len(s) == 3:
            ax.add_patch(Polygon([pos[v] for v in s], color=FILL, zorder=0))
            cx = np.mean([pos[v][0] for v in s]); cy = np.mean([pos[v][1] for v in s])
            ax.text(cx, cy, str(k), ha="center", va="center", fontsize=9,
                    color="black" if k != newest else "red")
    for k, s in enumerate(simplices[:upto], start=1):
        if len(s) == 2:
            a, b = pos[s[0]], pos[s[1]]
            ax.plot([a[0], b[0]], [a[1], b[1]], "-", color="red" if k == newest else "k",
                    lw=3 if k == newest else 1.8, zorder=1)
            if labels:
                ax.text((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, f"[{k}]", fontsize=8,
                        color="dimgray", ha="center", va="bottom")
    for k, s in enumerate(simplices[:upto], start=1):
        if len(s) == 1:
            p = pos[s[0]]
            ax.plot(*p, "o", color="red" if k == newest else "k", ms=7, zorder=2)
            ax.annotate(f"v{s[0]}", p, textcoords="offset points", xytext=(4, 4), fontsize=9)
    ax.set_title(title, fontsize=9)
    ax.set_aspect("equal"); ax.axis("off")


def plot_bd(bd, n, fname, title):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4))
    colors = {0: "tab:blue", 1: "tab:red"}
    y = 0
    inf_x = n + 1.5
    for p in sorted(bd):
        for (b, d) in bd[p]:
            dd = inf_x if d == np.inf else d
            ax1.plot([b, dd], [y, y], color=colors[p], lw=3)
            ax1.plot(b, y, "o", color=colors[p], ms=5)
            if d == np.inf:
                ax1.annotate("", xy=(inf_x + 0.4, y), xytext=(inf_x - 0.2, y),
                             arrowprops=dict(arrowstyle="->", color=colors[p], lw=2))
            else:
                ax1.plot(d, y, "o", mfc="white", mec=colors[p], ms=5)
            lab = f"H{p}: [{b},{'inf' if d == np.inf else d})"
            ax1.text(inf_x + 0.8, y, lab, va="center", fontsize=8)
            y += 1
    ax1.set_xticks(range(1, n + 1)); ax1.set_yticks([])
    ax1.set_xlim(0.5, inf_x + 4.5); ax1.invert_yaxis()
    ax1.set_title("barcode (closed dot = birth, open dot = death; [b,d) )", fontsize=9)
    ax1.set_xlabel("filtration index")
    top = n + 2
    ax2.plot([0, top], [0, top], "k--", lw=0.8)
    ax2.axhline(top, color="gray", ls=":", lw=0.8)
    for p in sorted(bd):
        xs = [b for b, d in bd[p]]; ys = [top if d == np.inf else d for b, d in bd[p]]
        ax2.scatter(xs, ys, color=colors[p], marker="o" if p == 0 else "s", s=50, label=f"Dgm{p}", zorder=3)
    ax2.text(0.3, top + 0.2, "infinity", fontsize=8, color="gray")
    ax2.set_xlim(0, top + 0.5); ax2.set_ylim(0, top + 0.9); ax2.set_aspect("equal")
    ax2.set_xlabel("birth b"); ax2.set_ylabel("death d"); ax2.legend(loc="lower right", fontsize=8)
    ax2.set_title("persistence diagram (points above diagonal d=b)", fontsize=9)
    fig.suptitle(title, fontsize=11)
    fig.tight_layout(); fig.savefig(os.path.join(HERE, fname), dpi=140); plt.close(fig)


# ---------- figure 1: 9-simplex filtration ----------
P9 = {1: (0, 0), 2: (2, 0), 3: (1, 1.7), 8: (3.4, 0.8)}
fig, axs = plt.subplots(1, 7, figsize=(19, 3.3))
notes = {3: "K3: v1,v2,v3 born (+)", 4: "K4: +[4]=23 kills v3 (3,4)", 5: "K5: +[5]=13 kills v2 (2,5)",
         6: "K6: +[6]=12 positive: loop born", 7: "K7: +7 = triangle kills loop (6,7)",
         8: "K8: +v8 born (+)", 9: "K9: +[9]=28 kills v8 (8,9)"}
for ax, k in zip(axs, range(3, 10)):
    draw_complex(ax, P9, EX9, k, True, newest=k, title=notes[k])
    ax.set_xlim(-0.4, 3.9); ax.set_ylim(-0.4, 2.0)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "ex9_filtration.png"), dpi=130); plt.close(fig)
plot_bd(b9, 9, "ex9_barcode_diagram.png", "9-simplex example: H0 [1,inf),[2,5),[3,4),[8,9);  H1 [6,7)")

# ---------- figure 2: 14-simplex complex ----------
P14 = {5: (0, 0), 1: (2, 0), 2: (4, 0), 4: (1, 1.7), 3: (3, 1.7)}
fig, axs = plt.subplots(1, 4, figsize=(16, 3.6))
for ax, (k, t) in zip(axs, [(9, "K9: tree, beta0=1 (connected)"), (11, "K11: +[10]=34, +[11]=13: two loops born"),
                            (13, "K13: 12 kills loop of 11; +[13]=14 born"), (14, "K14: 14 kills loop 13; hole 1-3-4 stays")]):
    draw_complex(ax, P14, EX14, k, True, newest=k, title=t)
    ax.set_xlim(-0.4, 4.4); ax.set_ylim(-0.4, 2.1)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "ex14_filtration.png"), dpi=130); plt.close(fig)
plot_bd(b14, 14, "ex14_barcode_diagram.png",
        "14-simplex exercise: H0 [1,inf),[2,8),[3,9),[4,7),[5,6);  H1 [10,inf),[11,12),[13,14)")

# ---------- figure 3: Cech vs Rips ----------
fig, axs = plt.subplots(1, 4, figsize=(18, 4.6))
s = 2.0
tri = np.array([(0, 0), (s, 0), (s / 2, s * np.sqrt(3) / 2)])
r = 0.53 * s  # s/2 <= r < s/sqrt(3)
for ax, mode in zip(axs[:2], ["Cech", "Rips"]):
    for p in tri:
        ax.add_patch(Circle(p, r, fc="#cfe3ff", ec="tab:blue", alpha=0.45))
    if mode == "Rips":
        ax.add_patch(Polygon(tri, color="orange", alpha=0.6))
    for a in range(3):
        for b in range(a + 1, 3):
            ax.plot(*zip(tri[a], tri[b]), "k-", lw=2)
    ax.plot(tri[:, 0], tri[:, 1], "ko")
    cc = tri.mean(axis=0)
    ax.plot(*cc, "x", color="red")
    ax.set_title(f"{mode}: equilateral side s=2, r=0.53s\n" +
                 ("pairwise balls meet, no common point -> hollow (beta1=1)" if mode == "Cech"
                  else "all pairwise d <= 2r -> filled triangle (beta1=0)"), fontsize=9)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.3, 3.3); ax.set_ylim(-1.3, 3.0)
# inclusion C^r in VR^r
ax = axs[2]
p, q = np.array([0, 0]), np.array([1.8, 0])
x = np.array([0.95, 0.3])
for c in (p, q):
    ax.add_patch(Circle(c, 1.0, fc="#cfe3ff", ec="tab:blue", alpha=0.4))
ax.plot(*zip(p, x), "g-"); ax.plot(*zip(x, q), "g-"); ax.plot(*zip(p, q), "k--")
for c, n in [(p, "p"), (q, "q")]:
    ax.plot(*c, "ko"); ax.annotate(n, c, xytext=(-12, -12), textcoords="offset points")
ax.plot(*x, "o", color="orange"); ax.annotate("x", x, xytext=(4, 4), textcoords="offset points")
ax.set_title("C^r in VR^r:  d(p,q) <= d(p,x)+d(x,q) <= 2r", fontsize=9)
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.3, 3.1); ax.set_ylim(-1.3, 1.3)
# counterexample P={0,2}, r=1
ax = axs[3]
ax.axhline(0, color="gray", lw=0.8)
ax.plot([-1, 1], [0.15, 0.15], color="tab:blue", lw=4, label="B(0,1)=[-1,1]")
ax.plot([1, 3], [-0.15, -0.15], color="tab:orange", lw=4, label="B(2,1)=[1,3]")
ax.plot([0, 2], [0, 0], "ko"); ax.plot(1, 0, "r*", ms=12)
ax.text(0, -0.45, "0", ha="center"); ax.text(2, -0.45, "2", ha="center"); ax.text(1, 0.3, "common point 1", ha="center", color="red", fontsize=8)
ax.set_title("P={0,2}, r=1: edge in C^1;  in VR^1 only with the 2r rule\n(rule d<=r: d=2>1, edge missing -> C^r not in VR^r)", fontsize=9)
ax.legend(loc="lower center", fontsize=8); ax.set_ylim(-1.2, 1.0); ax.set_xlim(-1.5, 3.5); ax.axis("off")
fig.tight_layout(); fig.savefig(os.path.join(HERE, "cech_vs_rips.png"), dpi=130); plt.close(fig)

# ---------- figure 4: growing balls / Cech filtration ----------
rng = np.random.default_rng(3)
ang = np.linspace(0, 2 * np.pi, 12, endpoint=False) + rng.normal(0, 0.02, 12)
pts = np.c_[np.cos(ang), np.sin(ang)] * (1 + rng.normal(0, 0.01, (12, 1)))
fig, axs = plt.subplots(1, 3, figsize=(13, 4.4))
for ax, rr in zip(axs, [0.2, 0.33, 1.05]):
    for pt in pts:
        ax.add_patch(Circle(pt, rr, fc="#cfe3ff", ec="tab:blue", alpha=0.35))
    n = len(pts)
    for a in range(n):
        for b in range(a + 1, n):
            if np.linalg.norm(pts[a] - pts[b]) <= 2 * rr:
                ax.plot(*zip(pts[a], pts[b]), "k-", lw=1)
    ax.plot(pts[:, 0], pts[:, 1], "ko", ms=4)
    ax.set_title(f"r={rr}: " + {0.2: "12 components (beta0=12)", 0.33: "a ring of 12 edges: beta0=1, beta1=1 (the circle)",
                                1.05: "all pairs within 2r: one big simplex, beta1=0"}[rr], fontsize=9)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-2.3, 2.3); ax.set_ylim(-2.3, 2.3)
fig.suptitle("Growing r gives a filtration: C^r in C^r' for r<=r'. Edges drawn: d(p,q) <= 2r (1-skeleton of Cech = of Rips in R^d)", fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "growing_balls.png"), dpi=130); plt.close(fig)
