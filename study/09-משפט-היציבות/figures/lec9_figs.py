"""Lecture 9 figures (stability theorem) + verification of every number in the lecture.

1. The exercise: points in (R^2, L_inf) pairwise <= 2 always have a "center" within 1;
   persistence diagrams do NOT. Checks the counterexample a=(1,6), b=(0,4), c=(3,7).
2. The filtration function on a triangle from the board is monotone.
3. The terrain exercise (lower-star filtration of heights 0,1,3,4,7): barcode.
4. Lecture 8's F, G as filtration functions: ||f-g||_inf = 1 = d_B  (the bound is tight).
5. Random test of the corollary for Cech and Rips (H0, H1): d_B <= eps.
Run:  python -P lec9_figs.py
"""
import os
import math
import random
import itertools
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle

HERE = os.path.dirname(os.path.abspath(__file__))
INF = float("inf")
FILL = "#9ecbff"
BLUE, RED, GREEN, GREY = "royalblue", "crimson", "seagreen", "#555555"


# ---------------------------------------------------------------- persistence (Z2 reduction)
def barcode_from_function(f):
    """f: dict simplex(tuple, sorted) -> value. Simplex-wise order by (value, dim). Returns {p: bars}."""
    order = sorted(f, key=lambda s: (f[s], len(s), s))
    idx = {s: k for k, s in enumerate(order)}
    cols = [set() if len(s) == 1 else {idx[tuple(sorted(t))] for t in itertools.combinations(s, len(s) - 1)}
            for s in order]
    lowinv, paired, bars = {}, set(), {}
    for j, c in enumerate(cols):
        while c and max(c) in lowinv:
            c ^= cols[lowinv[max(c)]]
        if c:
            i = max(c)
            lowinv[i] = j
            paired |= {i, j}
            p = len(order[i]) - 1
            if f[order[i]] != f[order[j]]:
                bars.setdefault(p, []).append((f[order[i]], f[order[j]]))
    for k, s in enumerate(order):
        if k not in paired:
            bars.setdefault(len(s) - 1, []).append((f[s], INF))
    return {p: sorted(v) for p, v in bars.items()}


def closure(top):
    out = set()
    for s in top:
        for k in range(1, len(s) + 1):
            out |= {tuple(sorted(t)) for t in itertools.combinations(s, k)}
    return out


# ---------------------------------------------------------------- bottleneck (as in lecture 8)
def linf(x, y):
    if x[1] == INF and y[1] == INF:
        return abs(x[0] - y[0])
    if x[1] == INF or y[1] == INF:
        return INF
    return max(abs(x[0] - y[0]), abs(x[1] - y[1]))


def delta(u):
    return (u[1] - u[0]) / 2


def bottleneck(X, Y):
    """Binary search over candidate values + perfect matching in G_r (lecture 8)."""
    n, m = len(X), len(Y)

    def feasible(r):
        adj = {u: [] for u in range(n + m)}
        for i in range(n):
            adj[i] += [n + j for j in range(m) if linf(X[i], Y[j]) <= r + 1e-12]
            if delta(X[i]) <= r + 1e-12:
                adj[i].append(i)
        for j in range(m):
            if delta(Y[j]) <= r + 1e-12:
                adj[n + j].append(n + j)
            adj[n + j] += list(range(n))
        match = {}

        def aug(u, seen):
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    if v not in match or aug(match[v], seen):
                        match[v] = u
                        return True
            return False
        return all(aug(u, set()) for u in range(n + m))

    cand = sorted({0.0} | {linf(x, y) for x in X for y in Y} | {delta(u) for u in X + Y})
    cand = [c for c in cand if c < INF] + [INF]
    lo, hi = 0, len(cand) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(cand[mid]):
            hi = mid
        else:
            lo = mid + 1
    return cand[lo]


# ================================================================ 1. the exercise
# (a) points: pairwise L_inf <= 2  =>  center of bounding box is within 1 of all
random.seed(1)
for _ in range(2000):
    c = (random.uniform(-5, 5), random.uniform(-5, 5))
    pts = [(c[0] + random.uniform(-1, 1), c[1] + random.uniform(-1, 1)) for _ in range(random.randint(2, 8))]
    if max(linf(p, q) for p in pts for q in pts) > 2:
        continue
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    z = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    assert max(linf(z, p) for p in pts) <= 1 + 1e-12
print("OK  points in (R^2, L_inf): pairwise <= 2  =>  bounding-box center within 1")

# (b) diagrams: counterexample
A, B, C = [(1, 6)], [(0, 4)], [(3, 7)]
D3 = {"D1": A, "D2": B, "D3": C}
for (n1, X), (n2, Y) in itertools.combinations(D3.items(), 2):
    d = bottleneck(X, Y)
    assert d <= 2, (n1, n2, d)
    print(f"OK  d_B({n1},{n2}) = {d:g}  (<= 2)")
assert bottleneck(B, C) == 2 and linf(B[0], C[0]) == 3   # b,c are matched to the diagonal

# brute-force search: no diagram with <= 2 points (grid 0.25) is within 1 of all three
grid = [(i / 4, j / 4) for i in range(-8, 41) for j in range(-8, 41) if j >= i]
best = min(max(bottleneck([], X) for X in D3.values()), 99)
for p in grid:
    best = min(best, max(bottleneck([p], X) for X in D3.values()))
assert best > 1, best
print(f"OK  best one-point/empty D: max distance = {best:g} > 1")
# two points: the second point must be near the diagonal or near a/b/c; restrict to a neighbourhood
near = [p for p in grid if min(linf(p, q[0]) for q in (A, B, C)) <= 1.5 or delta(p) <= 1]
best2 = INF
for p, q in itertools.combinations(near, 2):
    best2 = min(best2, max(bottleneck([p, q], X) for X in D3.values()))
assert best2 > 1, best2
print(f"OK  best two-point D (grid 0.25): max distance = {best2:g} > 1")

# the in-class attempt: three points along a line parallel to the diagonal -> a center exists
att = {"r": [(0, 1.5)], "g": [(1, 2.5)], "b": [(2, 3.5)]}
mid = [(1, 2.5)]
assert all(bottleneck(mid, X) <= 1 for X in att.values())


# ================================================================ 2. filtration function on a triangle
TRI = {("a",): 1, ("b",): 2, ("c",): 2, ("b", "c"): 2, ("a", "c"): 3, ("a", "b"): 4, ("a", "b", "c"): 5}
for s, v in TRI.items():
    for k in range(1, len(s)):
        for t in itertools.combinations(s, k):
            assert TRI[t] <= v, (t, s)
print("OK  triangle function is monotone:", barcode_from_function(TRI))


# ================================================================ 3. terrain exercise
H = {"p": 3, "q": 1, "r": 0, "s": 4, "m": 7}          # p=top-left, q=top-right, r=bottom-left, s=bottom-right, m=center
TOP = [("m", "p", "q"), ("m", "q", "s"), ("m", "r", "s"), ("m", "p", "r")]
K_T = closure(TOP)
f_h = {s: max(H[v] for v in s) for s in K_T}
BAR_T = barcode_from_function(f_h)
assert BAR_T == {0: [(0, INF), (1, 3)], 1: [(4, 7)]}, BAR_T
print("OK  terrain barcode:", BAR_T)


# ================================================================ 4. lecture 8 example as functions
f8 = {("a",): 0, ("b",): 0, ("c",): 0, ("d",): 0, ("a", "b"): 0, ("a", "c"): 0, ("a", "d"): 0,
      ("b", "c"): 1, ("b", "d"): 6, ("a", "b", "d"): 8, ("a", "b", "c"): 9}
g8 = {("a",): 0, ("b",): 0, ("c",): 0, ("d",): 0, ("a", "b"): 0, ("a", "c"): 0, ("a", "d"): 0,
      ("b", "c"): 2, ("b", "d"): 7, ("a", "b", "d"): 7, ("a", "b", "c"): 8}
norm = max(abs(f8[s] - g8[s]) for s in f8)
BF, BG = barcode_from_function(f8), barcode_from_function(g8)
assert BF[1] == [(1, 9), (6, 8)] and BG[1] == [(2, 8)]
dB = bottleneck(BF[1], BG[1])
assert norm == 1 and dB == 1
print(f"OK  lecture 8 example: ||f-g|| = {norm}, d_B(Dgm1) = {dB:g}  (tight)")


# ================================================================ 5. corollary: Cech and Rips
def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def meb_radius(P):
    """Radius of the minimum enclosing ball of <= 3 points in the plane."""
    if len(P) == 1:
        return 0.0
    if len(P) == 2:
        return dist(*P) / 2
    a, b, c = P
    sides = sorted([(dist(b, c), a, b, c), (dist(a, c), b, a, c), (dist(a, b), c, a, b)])
    L, opp, u, v = sides[-1]
    mid = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    if dist(mid, opp) <= L / 2 + 1e-12:        # right/obtuse: the longest side is a diameter
        return L / 2
    A_, B_, C_ = dist(b, c), dist(a, c), dist(a, b)
    area = abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2
    return A_ * B_ * C_ / (4 * area)


def filtration(P, kind):
    n = len(P)
    f = {}
    for k in (1, 2, 3):                         # 2-skeleton is enough for H0, H1
        for s in itertools.combinations(range(n), k):
            pts = [P[i] for i in s]
            if kind == "cech":
                f[s] = meb_radius(pts)
            else:
                f[s] = max([dist(p, q) for p, q in itertools.combinations(pts, 2)] or [0]) / 2
    return f


random.seed(7)
worst = {"cech": 0, "rips": 0}
for trial in range(150):
    n = random.randint(4, 7)
    T = [(random.uniform(0, 4), random.uniform(0, 4)) for _ in range(n)]
    eps = random.uniform(0.02, 0.6)
    Q = []
    for x in T:
        ang, rad = random.uniform(0, 2 * math.pi), eps * math.sqrt(random.random())
        Q.append((x[0] + rad * math.cos(ang), x[1] + rad * math.sin(ang)))
    for kind in ("cech", "rips"):
        fT, fQ = filtration(T, kind), filtration(Q, kind)
        nrm = max(abs(fT[s] - fQ[s]) for s in fT)
        assert nrm <= eps + 1e-9                         # the lemma in the proof
        bT, bQ = barcode_from_function(fT), barcode_from_function(fQ)
        for p in (0, 1):
            d = bottleneck(bT.get(p, []), bQ.get(p, []))
            assert d <= nrm + 1e-9, (kind, p, d, nrm)   # the stability theorem
            worst[kind] = max(worst[kind], d / eps)
print(f"OK  corollary on 150 random clouds: max d_B/eps  Cech = {worst['cech']:.3f}, Rips = {worst['rips']:.3f}")


# ================================================================ figures
def diagram_axes(ax, lo=-1, hi=9):
    ax.plot([lo, hi], [lo, hi], color=GREY, lw=1)
    ax.fill_between([lo, hi], [lo, hi], lo, color="#eeeeee", zorder=0)
    ax.set_xlim(lo, hi), ax.set_ylim(lo, hi)
    ax.set_aspect("equal")
    ax.set_xlabel("birth"), ax.set_ylabel("death")


def fig_exercise():
    fig, axs = plt.subplots(1, 2, figsize=(11, 5.2))
    ax = axs[0]
    pts = [(0.3, 0.2), (1.9, 0.6), (1.2, 1.9), (0.6, 1.4), (1.7, 1.5)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    z = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    ax.add_patch(Rectangle((min(xs), min(ys)), max(xs) - min(xs), max(ys) - min(ys), fill=False, ls="--", color=GREY))
    ax.add_patch(Rectangle((z[0] - 1, z[1] - 1), 2, 2, fill=False, color=GREEN, lw=2))
    ax.plot(xs, ys, "o", color=BLUE)
    ax.plot(*z, "*", color=GREEN, ms=16)
    ax.annotate("x = center", z, (z[0] + 0.15, z[1] - 0.35), color=GREEN)
    ax.set_title("Points in R^2: pairwise L_inf <= 2\n=> all inside a 2x2 box; its center x is within 1 of all")
    ax.set_xlim(-0.8, 2.8), ax.set_ylim(-0.8, 2.8), ax.set_aspect("equal")

    ax = axs[1]
    diagram_axes(ax, -1, 9)
    for (pt, col, name) in ((A[0], RED, "a=(1,6), delta=2.5"), (B[0], BLUE, "b=(0,4), delta=2"),
                            (C[0], GREEN, "c=(3,7), delta=2")):
        ax.plot(*pt, "o", color=col, ms=9)
        ax.add_patch(Rectangle((pt[0] - 1, pt[1] - 1), 2, 2, fill=False, color=col, lw=1.5, ls="--"))
        ax.annotate(name, pt, (pt[0] + 0.25, pt[1] + 0.25), color=col)
    ax.set_title("Diagrams D1={a}, D2={b}, D3={c}\n"
                 "d_B = 2 for every pair, but no D is within 1 of all three", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec9_exercise.png"), dpi=130)
    plt.close(fig)


TPOS = {"p": (0, 2), "q": (2, 2), "r": (0, 0), "s": (2, 0), "m": (1, 1)}


def draw_terrain(ax, upto=None, title=""):
    for s in K_T:
        if upto is not None and f_h[s] > upto:
            continue
        if len(s) == 3:
            ax.add_patch(Polygon([TPOS[v] for v in s], color=FILL, zorder=1))
        elif len(s) == 2:
            (x0, y0), (x1, y1) = TPOS[s[0]], TPOS[s[1]]
            ax.plot([x0, x1], [y0, y1], color="k", lw=1.6, zorder=2)
    for v, (x, y) in TPOS.items():
        if upto is None or H[v] <= upto:
            ax.plot(x, y, "o", color="k", ms=7, zorder=3)
            ax.annotate(str(H[v]), (x, y), (x + 0.08, y + 0.1), color=RED, fontsize=12, zorder=4)
    ax.set_xlim(-0.4, 2.5), ax.set_ylim(-0.4, 2.5), ax.set_aspect("equal"), ax.axis("off")
    ax.set_title(title)


def fig_terrain():
    fig, ax = plt.subplots(figsize=(3.4, 3.4))
    draw_terrain(ax, None, "K with heights h(v)")
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec9_terrain.png"), dpi=130)
    plt.close(fig)

    fig, axs = plt.subplots(1, 6, figsize=(16, 3.2), gridspec_kw={"width_ratios": [1, 1, 1, 1, 1, 1.25]})
    for ax, t in zip(axs, (0, 1, 3, 4, 7)):
        draw_terrain(ax, t, f"water level {t}")
    ax = axs[5]
    diagram_axes(ax, -0.5, 8.5)
    ax.axhline(8, color=GREY, lw=0.8, ls=":")
    ax.plot(0, 8, "o", color=BLUE, ms=8); ax.annotate("H0 (0,inf)", (0, 8), (0.3, 7.3), color=BLUE)
    ax.plot(1, 3, "o", color=BLUE, ms=8); ax.annotate("H0 (1,3)", (1, 3), (1.3, 2.2), color=BLUE)
    ax.plot(4, 7, "s", color=RED, ms=8); ax.annotate("H1 (4,7)", (4, 7), (4.3, 6.2), color=RED)
    ax.set_title("persistence diagram")
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec9_terrain_solution.png"), dpi=130)
    plt.close(fig)


POS8 = {"a": (0, 0), "b": (1, 0), "c": (1, 1), "d": (1, -1)}


def draw_function(ax, f, title, other=None):
    for s, v in f.items():
        if len(s) == 3:
            ax.add_patch(Polygon([POS8[u] for u in s], color=FILL, zorder=1))
            cx = sum(POS8[u][0] for u in s) / 3
            cy = sum(POS8[u][1] for u in s) / 3
            hot = other is not None and other[s] != v
            ax.text(cx, cy, str(v), ha="center", va="center", fontsize=13,
                    color=RED if hot else "k", fontweight="bold" if hot else None, zorder=4)
        elif len(s) == 2:
            (x0, y0), (x1, y1) = POS8[s[0]], POS8[s[1]]
            ax.plot([x0, x1], [y0, y1], color="k", lw=1.6, zorder=2)
            hot = other is not None and other[s] != v
            ax.text((x0 + x1) / 2 + (0.08 if x0 == x1 else 0), (y0 + y1) / 2 + (0.06 if y0 == y1 else 0), str(v),
                    fontsize=12, color=RED if hot else GREY, fontweight="bold" if hot else None, zorder=4,
                    bbox=dict(fc="white", ec="none", pad=0.5))
    for u, (x, y) in POS8.items():
        ax.plot(x, y, "o", color="k", ms=6, zorder=3)
        ax.annotate(f"{u}:{f[(u,)]}", (x, y), (x - 0.22 if u == "a" else x + 0.07, y - 0.15), fontsize=10)
    ax.set_xlim(-0.4, 1.5), ax.set_ylim(-1.3, 1.3), ax.set_aspect("equal"), ax.axis("off")
    ax.set_title(title)


def fig_fg():
    fig, axs = plt.subplots(1, 3, figsize=(12, 4.2), gridspec_kw={"width_ratios": [1, 1, 1.35]})
    draw_function(axs[0], f8, "f (filtration F)", g8)
    draw_function(axs[1], g8, "g (filtration G)", f8)
    ax = axs[2]
    diagram_axes(ax, -0.5, 10)
    for pt, lab in ((BF[1][0], "(1,9)"), (BF[1][1], "(6,8)")):
        ax.plot(*pt, "o", color=BLUE, ms=8); ax.annotate(lab, pt, (pt[0] + 0.3, pt[1] + 0.2), color=BLUE)
    y = BG[1][0]
    ax.plot(*y, "s", color=RED, ms=8); ax.annotate("(2,8)", y, (y[0] - 1.6, y[1] + 0.3), color=RED)
    ax.annotate("", y, BF[1][0], arrowprops=dict(arrowstyle="-", color=GREEN, lw=2))
    ax.annotate("", (7, 7), BF[1][1], arrowprops=dict(arrowstyle="-", color=GREEN, lw=2, ls="--"))
    ax.set_title("Dgm1: d_B = 1 = ||f - g||_inf\n(blue = F, red = G)")
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec9_fg.png"), dpi=130)
    plt.close(fig)


def fig_cech_proof():
    fig, ax = plt.subplots(figsize=(6, 5.2))
    X = [(0, 0), (3, 0.4), (1.2, 2.6)]
    Y = [(-0.35, -0.3), (3.3, 0.1), (1.5, 2.95)]
    # circumcenter of X (acute triangle) = center z of the minimum enclosing ball
    (ax_, ay), (bx, by), (cx, cy) = X
    d = 2 * (ax_ * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    zx = ((ax_**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    zy = ((ax_**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax_ - cx) + (cx**2 + cy**2) * (bx - ax_)) / d
    z = (zx, zy)
    R = dist(z, X[0])
    eps = max(dist(x, y) for x, y in zip(X, Y))
    ax.add_patch(Circle(z, R, fill=False, color=BLUE, lw=2))
    ax.add_patch(Circle(z, R + eps, fill=False, color=RED, lw=1.5, ls="--"))
    ax.plot(*z, "k*", ms=12); ax.annotate("z", z, (z[0] + 0.08, z[1] + 0.1), fontsize=12)
    for i, (x, y) in enumerate(zip(X, Y), 1):
        ax.plot(*x, "o", color=BLUE, ms=8); ax.plot(*y, "s", color=RED, ms=7)
        ax.plot([x[0], y[0]], [x[1], y[1]], color=GREY, lw=1)
        ux, uy = x[0] - z[0], x[1] - z[1]
        nn = math.hypot(ux, uy)
        ax.annotate(f"x{i}", x, (x[0] - 0.45 * ux / nn - 0.1, x[1] - 0.45 * uy / nn - 0.05), color=BLUE)
        ax.annotate(f"y{i}", y, (y[0] + 0.25 * ux / nn - 0.1, y[1] + 0.25 * uy / nn - 0.05), color=RED)
    ax.plot([z[0], X[1][0]], [z[1], X[1][1]], color=BLUE, lw=1)
    ax.text((z[0] + X[1][0]) / 2, (z[1] + X[1][1]) / 2 + 0.1, "f_T(sigma)", color=BLUE)
    ax.set_title("Cech: ball of radius f_T(sigma) around z holds all x_i;\n"
                 "radius f_T(sigma)+eps holds all y_i  =>  f_Q(sigma) <= f_T(sigma)+eps", fontsize=10)
    ax.set_aspect("equal"), ax.axis("off")
    ax.set_xlim(z[0] - R - eps - 0.2, z[0] + R + eps + 0.2), ax.set_ylim(z[1] - R - eps - 0.2, z[1] + R + eps + 0.2)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "lec9_cech_proof.png"), dpi=130)
    plt.close(fig)


fig_exercise()
fig_terrain()
fig_fg()
fig_cech_proof()
print("figures written to", HERE)
