"""Lecture 8 figures (bottleneck distance) + verification of every number in the lecture.

1. Barcodes of the two filtrations F, G (computed by Z2 column reduction).
2. Bottleneck distances of all lecture examples, computed twice:
   brute force over all partial matchings, and binary search + perfect matching in G_r.
3. Figures: filtrations, matching on the diagram, the t example, greedy counterexample, G_r.
Run:  python -P lec8_figs.py
"""
import os
import itertools
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))
INF = float("inf")
FILL = "#9ecbff"
BLUE, RED, GREEN = "royalblue", "crimson", "seagreen"


# ---------------------------------------------------------------- persistence
def barcode(stages):
    """stages: list of (time, [simplices added]). Returns {p: [(b, d)]}, zero-length bars dropped."""
    order = []
    for t, simp in stages:
        for s in sorted(simp, key=len):
            order.append((t, tuple(sorted(s))))
    idx = {frozenset(s): k for k, (_, s) in enumerate(order)}
    cols = []
    for _, s in order:
        cols.append(set() if len(s) == 1 else
                    {idx[frozenset(f)] for f in itertools.combinations(s, len(s) - 1)})
    lowinv, paired = {}, set()
    bars = {}
    for j, c in enumerate(cols):
        while c and max(c) in lowinv:
            c ^= cols[lowinv[max(c)]]
        if c:
            i = max(c)
            lowinv[i] = j
            paired |= {i, j}
            p = len(order[i][1]) - 1
            if order[i][0] != order[j][0]:
                bars.setdefault(p, []).append((order[i][0], order[j][0]))
    for k, (t, s) in enumerate(order):
        if k not in paired:
            bars.setdefault(len(s) - 1, []).append((t, INF))
    return {p: sorted(v) for p, v in bars.items()}


V = [("a",), ("b",), ("c",), ("d",)]
STAR = [("a", "b"), ("a", "c"), ("a", "d")]
F_STAGES = [(0, V + STAR), (1, [("b", "c")]), (6, [("b", "d")]),
            (8, [("a", "b", "d")]), (9, [("a", "b", "c")])]
G_STAGES = [(0, V + STAR), (2, [("b", "c")]), (7, [("b", "d"), ("a", "b", "d")]),
            (8, [("a", "b", "c")])]
BF, BG = barcode(F_STAGES), barcode(G_STAGES)
assert BF == {0: [(0, INF)], 1: [(1, 9), (6, 8)]}, BF
assert BG == {0: [(0, INF)], 1: [(2, 8)]}, BG


# ---------------------------------------------------------------- bottleneck
def linf(x, y):
    return max(abs(x[0] - y[0]), abs(x[1] - y[1]))


def delta(u):
    return (u[1] - u[0]) / 2


def bottleneck_brute(X, Y):
    """min over partial matchings M of max(0, matched L_inf, delta of unmatched)."""
    best = INF
    n, m = len(X), len(Y)
    for k in range(min(n, m) + 1):
        for xs in itertools.combinations(range(n), k):
            for ys in itertools.permutations(range(m), k):
                cost = 0.0
                for i, j in zip(xs, ys):
                    cost = max(cost, linf(X[i], Y[j]))
                for i in set(range(n)) - set(xs):
                    cost = max(cost, delta(X[i]))
                for j in set(range(m)) - set(ys):
                    cost = max(cost, delta(Y[j]))
                best = min(best, cost)
    return best


def graph_Gr(X, Y, r):
    """Lecture's bipartite graph. L = X u Y*, R = X* u Y. Returns adjacency L-index -> R-indices."""
    n, m = len(X), len(Y)
    # L: 0..n-1 = X, n..n+m-1 = Y*;  R: 0..n-1 = X*, n..n+m-1 = Y
    adj = {u: [] for u in range(n + m)}
    for i in range(n):
        for j in range(m):
            if linf(X[i], Y[j]) <= r:
                adj[i].append(n + j)          # type (a): x -- y
        if delta(X[i]) <= r:
            adj[i].append(i)                  # type (b): x -- x*
    for j in range(m):
        if delta(Y[j]) <= r:
            adj[n + j].append(n + j)          # type (b): y* -- y
        for i in range(n):
            adj[n + j].append(i)              # type (c): y* -- x*  (all pairs)
    return adj


def perfect_matching(adj, size):
    match_r = {}

    def try_(u, seen):
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                if v not in match_r or try_(match_r[v], seen):
                    match_r[v] = u
                    return True
        return False
    return all(try_(u, set()) for u in range(size)), match_r


def bottleneck_matching(X, Y):
    cand = sorted({0.0} | {linf(x, y) for x in X for y in Y} | {delta(u) for u in X + Y})
    lo, hi = 0, len(cand) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if perfect_matching(graph_Gr(X, Y, cand[mid]), len(X) + len(Y))[0]:
            hi = mid
        else:
            lo = mid + 1
    return cand[lo]


x, z, y, t = (1, 9), (6, 8), (2, 8), (1, 9)
CASES = {
    "main: Dgm1(F) vs Dgm1(G)": ([x, z], [y], 1),
    "add t=(1,9) to Dgm1(G)": ([x, z], [y, t], 3),
    "add 10 copies of z to Dgm1(F)": ([x, z] + [z] * 10, [y], 1),
    "add 10 copies of x to Dgm1(F)": ([x, z] + [x] * 10, [y], 4),
    "greedy counterexample": ([(3, 12), (0, 12)], [(2, 13), (5, 11)], 2),
}
for name, (X, Y, expected) in CASES.items():
    b2 = bottleneck_matching(X, Y)
    if len(X) + len(Y) <= 6:
        b1 = bottleneck_brute(X, Y)
        assert b1 == b2, (name, b1, b2)
    assert b2 == expected, (name, b2, expected)
    print(f"OK  {name}: d_B = {b2:g}")
# triangle inequality / symmetry sanity on random small diagrams
import random
random.seed(1)
for _ in range(300):
    D = [[tuple(sorted(random.sample(range(10), 2))) for _ in range(random.randint(0, 3))] for _ in range(3)]
    A, B, C = D
    ab, ba = bottleneck_brute(A, B), bottleneck_brute(B, A)
    assert ab == ba
    assert bottleneck_brute(A, C) <= ab + bottleneck_brute(B, C) + 1e-9
print("OK  symmetry and triangle inequality on 300 random triples")


# ---------------------------------------------------------------- drawing
POS = {"a": (0, 0), "b": (1, 0), "c": (1, 1), "d": (1, -1)}


def draw_complex(ax, simplices, title):
    for s in simplices:
        if len(s) == 3:
            ax.add_patch(Polygon([POS[v] for v in s], color=FILL, zorder=1))
    for s in simplices:
        if len(s) == 2:
            (x0, y0), (x1, y1) = POS[s[0]], POS[s[1]]
            ax.plot([x0, x1], [y0, y1], color="k", lw=1.6, zorder=2)
    for v, (px, py) in POS.items():
        ax.plot(px, py, "o", color="k", ms=5, zorder=3)
        ax.text(px + (-0.18 if v == "a" else 0.12), py + 0.05, v, fontsize=10)
    ax.set_title(title, fontsize=10)
    ax.set_xlim(-0.4, 1.4); ax.set_ylim(-1.3, 1.3)
    ax.set_aspect("equal"); ax.axis("off")


def cumulative(stages, times):
    out = []
    for T in times:
        out.append([s for t, simp in stages if t <= T for s in simp])
    return out


def fig_filtrations():
    times_F, times_G = [0, 1, 6, 8, 9], [0, 2, 7, 8]
    fig = plt.figure(figsize=(12, 7.6))
    gs = fig.add_gridspec(3, 6, height_ratios=[1, 1, 1.25])
    for k, (T, cx) in enumerate(zip(times_F, cumulative(F_STAGES, times_F))):
        draw_complex(fig.add_subplot(gs[0, k]), cx, f"F, time {T}")
    for k, (T, cx) in enumerate(zip(times_G, cumulative(G_STAGES, times_G))):
        draw_complex(fig.add_subplot(gs[1, k]), cx, f"G, time {T}")
    fig.text(0.86, 0.80, "F: bc at 1, bd at 6,\nabd filled at 8,\nabc filled at 9", fontsize=9)
    fig.text(0.72, 0.50, "G: bc at 2,\nbd and abd together at 7\n(cycle born and killed at once:\nzero-length, on the diagonal),\nabc filled at 8", fontsize=9)
    for k, (B, name) in enumerate([(BF, "F"), (BG, "G")]):
        ax = fig.add_subplot(gs[2, 3 * k:3 * k + 3])
        row = 0
        for p, col in [(0, RED), (1, BLUE)]:
            for b, d in B.get(p, []):
                ax.plot([b, 10 if d == INF else d], [row, row], color=col, lw=4)
                ax.text(-0.3, row, f"H{p}", va="center", ha="right", color=col, fontsize=9)
                if d == INF:
                    ax.annotate("", xy=(10.3, row), xytext=(9.6, row),
                                arrowprops=dict(arrowstyle="->", color=col))
                row += 1
        ax.set_xlim(-1, 10.5); ax.set_ylim(-0.7, row - 0.3)
        ax.set_xticks(range(0, 10)); ax.set_yticks([])
        ax.set_title(f"Barcode of {name}  (computed by column reduction)", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec8_filtrations.png"), dpi=130)
    plt.close(fig)


def diagram_axes(ax, top=10):
    ax.plot([0, top], [0, top], color="k", lw=1)
    ax.fill_between([0, top], [0, top], 0, color="0.93")
    ax.set_xlim(0, top); ax.set_ylim(0, top)
    ax.set_xticks(range(0, top + 1)); ax.set_yticks(range(0, top + 1))
    ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_xlabel("birth b"); ax.set_ylabel("death d")
    ax.text(top - 1.6, top - 0.6, "diagonal", fontsize=8, rotation=45)


def square(ax, c, r, col):
    ax.add_patch(Rectangle((c[0] - r, c[1] - r), 2 * r, 2 * r, fill=False, ls="--", ec=col, lw=1))


def fig_matching():
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 5.6))
    # left: the optimal matching, cost 1
    ax = axs[0]; diagram_axes(ax)
    q = (7, 7)
    ax.plot(*zip(x, y), color="k", lw=1.5); ax.plot(*zip(z, q), color="k", lw=1.5)
    for p, lab, col in [(x, "x=(1,9)", BLUE), (z, "z=(6,8)", BLUE), (y, "y=(2,8)", RED)]:
        ax.plot(*p, "o", color=col, ms=8)
        ax.text(p[0] + 0.25, p[1] + 0.25, lab, color=col, fontsize=9)
    ax.plot(*q, "o", color=GREEN, ms=7); ax.text(7.25, 6.4, "q=(7,7)", color=GREEN, fontsize=9)
    square(ax, x, 1, "0.4"); square(ax, z, 1, "0.4")
    ax.set_title("Optimal matching: x-y (cost 1), z-q (cost 1)\n"
                 "dashed squares = L_inf balls of radius 1.  d_B = 1", fontsize=10)
    # right: with the extra red point t, d_B = 3
    ax = axs[1]; diagram_axes(ax)
    ydiag = (5, 5); zdiag = (7, 7)
    ax.plot(*zip(y, ydiag), color="k", lw=1.5); ax.plot(*zip(z, zdiag), color="k", lw=1.5)
    for p, lab, col, dx in [(x, "x", BLUE, -0.6), (z, "z", BLUE, 0.25), (y, "y", RED, 0.25), (t, "t", RED, 0.3)]:
        ax.plot(*p, "o", color=col, ms=9 if lab == "x" else 6)
        ax.text(p[0] + dx, p[1] + 0.3, lab, color=col, fontsize=10)
    ax.plot(*ydiag, "o", color=GREEN, ms=6); ax.plot(*zdiag, "o", color=GREEN, ms=6)
    ax.text(5.2, 4.4, "(5,5): cost 3", fontsize=9, color=GREEN)
    ax.text(7.2, 6.4, "(7,7): cost 1", fontsize=9, color=GREEN)
    ax.set_title("Add t=(1,9) to the red diagram (same place as x)\n"
                 "best: t-x (0), y-diagonal (3), z-diagonal (1).  d_B = 3", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec8_matching.png"), dpi=130)
    plt.close(fig)


def fig_greedy():
    X = [(3, 12), (0, 12)]; Y = [(2, 13), (5, 11)]
    fig, axs = plt.subplots(1, 2, figsize=(11, 5.4))
    for ax, pairs, title in [
        (axs[0], [(X[0], Y[0]), (X[1], Y[1])], "Greedy: take the closest pair first\n(3,12)-(2,13) cost 1, then (0,12)-(5,11) cost 5.  Cost = 5"),
        (axs[1], [(X[0], Y[1]), (X[1], Y[0])], "Optimal: cross matching\n(3,12)-(5,11) cost 2, (0,12)-(2,13) cost 2.  d_B = 2"),
    ]:
        diagram_axes(ax, 14)
        for a, b in pairs:
            ax.plot(*zip(a, b), color="k", lw=1.5)
            ax.text((a[0] + b[0]) / 2 + 0.1, (a[1] + b[1]) / 2 - 0.5, f"{linf(a, b):g}", fontsize=10)
        for p in X:
            ax.plot(*p, "o", color=BLUE, ms=8); ax.text(p[0] - 0.4, p[1] + 0.35, str(p), color=BLUE, fontsize=8)
        for p in Y:
            ax.plot(*p, "o", color=RED, ms=8); ax.text(p[0] + 0.2, p[1] + 0.3, str(p), color=RED, fontsize=8)
        ax.set_title(title, fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec8_greedy.png"), dpi=130)
    plt.close(fig)


def fig_Gr():
    X, Y, r = [x, z], [y], 1
    adj = graph_Gr(X, Y, r)
    ok, match_r = perfect_matching(adj, 3)
    assert ok
    Lnames = ["x", "z", "y*"]; Rnames = ["x*", "z*", "y"]
    kind = {}
    for u, vs in adj.items():
        for v in vs:
            if u < 2 and v == 2:
                kind[(u, v)] = "a"
            elif (u < 2 and v == u) or (u == 2 and v == 2):
                kind[(u, v)] = "b"
            else:
                kind[(u, v)] = "c"
    fig, ax = plt.subplots(figsize=(7, 4.6))
    Ly = {0: 2, 1: 1, 2: 0}; Ry = {0: 2, 1: 1, 2: 0}
    style = {"a": ("k", "-"), "b": (GREEN, "--"), "c": ("0.6", ":")}
    matched = {(u, v) for v, u in match_r.items()}
    for (u, v), kd in kind.items():
        col, ls = style[kd]
        ax.plot([0, 3], [Ly[u], Ry[v]], color=col, ls=ls, lw=4 if (u, v) in matched else 1.3)
    for i, nme in enumerate(Lnames):
        ax.plot(0, Ly[i], "o", ms=22, color=BLUE if i < 2 else "0.8")
        ax.text(0, Ly[i], nme, ha="center", va="center", fontsize=10, color="w" if i < 2 else "k")
    for i, nme in enumerate(Rnames):
        ax.plot(3, Ry[i], "o", ms=22, color=RED if i == 2 else "0.8")
        ax.text(3, Ry[i], nme, ha="center", va="center", fontsize=10, color="w" if i == 2 else "k")
    ax.text(-0.3, 2.6, "L = X u Y*", fontsize=10); ax.text(2.6, 2.6, "R = X* u Y", fontsize=10)
    ax.text(0.2, -0.75, "solid: (a) x-y with L_inf <= r    dashed: (b) u-u* with delta(u) <= r\n"
            "dotted: (c) every X* to every Y*    thick: the perfect matching found",
            fontsize=8.5)
    ax.set_title("G_r for the main example, r = 1: perfect matching exists, so d_B <= 1", fontsize=10)
    ax.set_xlim(-0.6, 3.6); ax.set_ylim(-1.0, 2.9); ax.axis("off")
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec8_Gr.png"), dpi=130)
    plt.close(fig)
    # just below 1 there is no perfect matching
    assert not perfect_matching(graph_Gr(X, Y, 0.99), 3)[0]


fig_filtrations(); fig_matching(); fig_greedy(); fig_Gr()
print("figures written to", HERE.encode("ascii", "replace").decode())
