"""Generate the geometric illustrations used in the convex optimization notes.

Run:  python3 figures/make_figures.py
All labels are kept in English / LaTeX math so no CJK font is required.
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Polygon, FancyArrowPatch

OUT = os.path.dirname(os.path.abspath(__file__))

# --- shared style -----------------------------------------------------------
SET_FACE = "#cfe0f3"      # convex set fill
SET_EDGE = "#3f6fa8"      # convex set outline
BAD_FACE = "#f6d6cf"      # non-convex set fill
BAD_EDGE = "#b4553f"      # non-convex set outline
ACCENT = "#c0392b"        # highlighted line / vector
ACCENT2 = "#1f7a5a"       # secondary highlight
GREY = "#6b6b6b"

plt.rcParams.update({
    "font.size": 11,
    "mathtext.fontset": "cm",
    "axes.linewidth": 0.9,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
})


def clean(ax, xlim, ylim, aspect=True):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    if aspect:
        ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])


def axes_cross(ax, xlim, ylim, lw=0.8):
    """Draw a light x/y axis cross through the origin."""
    ax.annotate("", xy=(xlim[1], 0), xytext=(xlim[0], 0),
                arrowprops=dict(arrowstyle="->", lw=lw, color=GREY))
    ax.annotate("", xy=(0, ylim[1]), xytext=(0, ylim[0]),
                arrowprops=dict(arrowstyle="->", lw=lw, color=GREY))


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    print("wrote", path)


def convex_hull(pts):
    """Andrew's monotone chain; returns hull vertices counter-clockwise."""
    pts = sorted(map(tuple, pts))
    if len(pts) <= 2:
        return np.array(pts)

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return np.array(lower[:-1] + upper[:-1])


def nearest_on_polygon(poly, p, samples=600):
    """Closest point of a convex polygon (given by its vertices) to p."""
    bd = np.vstack([poly, poly[:1]])
    best, bestd = None, np.inf
    for i in range(len(bd) - 1):
        p0, p1 = bd[i], bd[i + 1]
        for t in np.linspace(0, 1, samples):
            q = p0 + t * (p1 - p0)
            dd = np.linalg.norm(q - p)
            if dd < bestd:
                bestd, best = dd, q
    return best


def blob(cx, cy, r, wobble, n=200, seed=0):
    """A smooth convex-looking closed curve (star-shaped, mildly perturbed)."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    rad = r * (1 + wobble * np.cos(2 * t + rng.uniform(0, 3)) * 0.5
               + wobble * np.sin(3 * t + rng.uniform(0, 3)) * 0.25)
    return np.column_stack([cx + rad * np.cos(t), cy + rad * np.sin(t)])


# ===========================================================================
# 1. Subgradient of |x| at 0
# ===========================================================================
def fig_subgradient():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2))

    # -- left: the bundle of supporting lines at 0 --
    x = np.linspace(-2, 2, 400)
    ax1.plot(x, np.abs(x), color=SET_EDGE, lw=2.6, zorder=4)
    ax1.text(-2.05, 2.05, r"$f(x)=|x|$", color=SET_EDGE, fontsize=13,
             va="bottom")

    xl = np.linspace(-1.7, 1.7, 100)
    for g in [-1.0, -0.7, -0.35, 0.0, 0.35, 0.7, 1.0]:
        style = dict(color=ACCENT, lw=1.6, zorder=3) if abs(g) == 1.0 else \
                dict(color=ACCENT, lw=1.0, ls="--", alpha=0.8, zorder=3)
        ax1.plot(xl, g * xl, **style)

    # epigraph shading
    ax1.fill_between(x, np.abs(x), 2.35, color=SET_FACE, alpha=0.55, zorder=1)
    ax1.text(0.75, 1.85, r"$\mathrm{epi}(f)$", color=SET_EDGE, fontsize=13)

    ax1.plot([0], [0], "o", color="black", ms=6, zorder=6)
    ax1.text(0, -2.35, r"every line $y=gx$ with $g\in[-1,1]$ stays below $f$"
             "\n" r"$\Longrightarrow\ g\in\partial f(0)=[-1,1]$",
             fontsize=10.5, color=ACCENT, ha="center", va="top")
    ax1.set_xlim(-2.2, 2.2)
    ax1.set_ylim(-3.1, 2.4)
    axes_cross(ax1, (-2.1, 2.1), (-2.1, 2.3))
    ax1.set_xticks([])
    ax1.set_yticks([])
    for s in ax1.spines.values():
        s.set_visible(False)
    ax1.set_title(r"(a) supporting lines of $|x|$ at $x=0$", fontsize=11)

    # -- right: the subdifferential as a set-valued map --
    ax2.plot([-2, 0], [-1, -1], color=ACCENT2, lw=2.4)
    ax2.plot([0, 2], [1, 1], color=ACCENT2, lw=2.4)
    ax2.plot([0, 0], [-1, 1], color=ACCENT, lw=3.2, solid_capstyle="round")
    ax2.plot([0, 0], [-1, 1], "o", color=ACCENT, ms=5)
    ax2.plot([0], [-1], "o", color="white", mec=ACCENT2, ms=6, zorder=5)
    ax2.plot([0], [1], "o", color="white", mec=ACCENT2, ms=6, zorder=5)

    ax2.annotate(r"$\partial f(0)=[-1,1]$", xy=(0, 0.15), xytext=(0.35, 0.15),
                 fontsize=12, color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2))
    ax2.text(-1.9, -1.45, r"$\partial f(x)=\{-1\}$", color=ACCENT2, fontsize=11)
    ax2.text(0.75, 1.25, r"$\partial f(x)=\{+1\}$", color=ACCENT2, fontsize=11)

    ax2.set_xlim(-2.3, 2.4)
    ax2.set_ylim(-3.1, 2.4)
    axes_cross(ax2, (-2.1, 2.15), (-1.85, 1.85))
    ax2.text(2.2, -0.32, r"$x$", fontsize=13)
    ax2.text(0.1, 1.9, r"$\partial f(x)$", fontsize=13)
    ax2.set_xticks([])
    ax2.set_yticks([])
    for s in ax2.spines.values():
        s.set_visible(False)
    ax2.set_title(r"(b) $\partial f$ is set-valued at the kink", fontsize=11)

    fig.tight_layout()
    save(fig, "fig-subgradient-abs.png")


# ===========================================================================
# 2. Convex set / convex hull / cone / conic hull
# ===========================================================================
def fig_convex_sets():
    fig, axes = plt.subplots(2, 2, figsize=(9.5, 8.6))
    (a, b), (c, d) = axes

    # (a) convex vs non-convex
    cv = blob(-0.95, 0, 0.85, 0.12, seed=1)
    cv = convex_hull(cv)
    a.add_patch(Polygon(cv, closed=True, fc=SET_FACE, ec=SET_EDGE, lw=1.8))
    p, q = np.array([-1.55, -0.42]), np.array([-0.42, 0.55])
    a.plot(*zip(p, q), color=ACCENT, lw=1.8)
    a.plot(*zip(p, q), "o", color=ACCENT, ms=5)
    a.text(-1.75, -0.62, r"$\mathbf{x}$", color=ACCENT, fontsize=12)
    a.text(-0.36, 0.6, r"$\mathbf{y}$", color=ACCENT, fontsize=12)
    a.text(-1.35, -1.3, "convex", ha="center", color=SET_EDGE, fontsize=11)

    # non-convex: a C / crescent shape
    th = np.linspace(-0.75 * np.pi, 0.75 * np.pi, 120)
    outer = np.column_stack([1.35 + 0.95 * np.cos(th), 0.95 * np.sin(th)])
    inner = np.column_stack([1.35 + 0.45 * np.cos(th[::-1]),
                             0.45 * np.sin(th[::-1])])
    cres = np.vstack([outer, inner])
    b_ = Polygon(cres, closed=True, fc=BAD_FACE, ec=BAD_EDGE, lw=1.8)
    a.add_patch(b_)
    p2, q2 = np.array([0.72, -0.63]), np.array([0.72, 0.63])
    a.plot(*zip(p2, q2), color=ACCENT, lw=1.8, ls="--")
    a.plot(*zip(p2, q2), "o", color=ACCENT, ms=5)
    a.text(0.42, -0.85, r"$\mathbf{x}$", color=ACCENT, fontsize=12)
    a.text(0.42, 0.66, r"$\mathbf{y}$", color=ACCENT, fontsize=12)
    a.annotate("segment leaves\nthe set", xy=(0.72, 0.0), xytext=(1.15, -1.25),
               fontsize=9.5, color=BAD_EDGE, ha="center",
               arrowprops=dict(arrowstyle="->", color=BAD_EDGE, lw=1.1))
    clean(a, (-2.3, 2.5), (-1.75, 1.6))
    a.set_title("(a) convex set vs. non-convex set", fontsize=11)

    # (b) convex hull of a point set
    rng = np.random.default_rng(7)
    pts = rng.uniform(-1.15, 1.15, size=(14, 2))
    hull = convex_hull(pts)
    b.add_patch(Polygon(hull, closed=True, fc=SET_FACE, ec=SET_EDGE,
                        lw=1.8, alpha=0.85))
    b.plot(pts[:, 0], pts[:, 1], "o", color="black", ms=5, zorder=5)
    b.plot(hull[:, 0], hull[:, 1], "o", color=ACCENT, ms=6.5, zorder=6)
    b.text(0.0, 1.42, r"$\mathrm{conv}(S)$: smallest convex set $\supseteq S$",
           ha="center", color=SET_EDGE, fontsize=10.5)
    clean(b, (-1.7, 1.7), (-1.55, 1.75))
    b.set_title(r"(b) convex hull of a point set $S$", fontsize=11)

    # (c) a cone
    c_dirs = [(np.cos(t), np.sin(t)) for t in (0.30, 1.15)]
    big = 6.0
    wedge = np.array([[0, 0],
                      [c_dirs[0][0] * big, c_dirs[0][1] * big],
                      [c_dirs[1][0] * big, c_dirs[1][1] * big]])
    c.add_patch(Polygon(wedge, closed=True, fc=SET_FACE, ec=SET_EDGE, lw=1.8))
    xpt = np.array([np.cos(0.72), np.sin(0.72)]) * 0.95
    c.annotate("", xy=xpt, xytext=(0, 0),
               arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.0))
    c.annotate("", xy=xpt * 2.1, xytext=xpt,
               arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.0, ls=":"))
    c.text(xpt[0] + 0.1, xpt[1] - 0.15, r"$\mathbf{x}$", color=ACCENT,
           fontsize=12)
    c.text(xpt[0] * 2.1 + 0.08, xpt[1] * 2.1, r"$\lambda\mathbf{x},\ \lambda\geq 0$",
           color=ACCENT, fontsize=11)
    c.plot([0], [0], "o", color="black", ms=5, zorder=6)
    c.text(-0.28, -0.24, r"$\mathbf{0}$", fontsize=11)
    axes_cross(c, (-0.75, 3.1), (-0.75, 3.1))
    clean(c, (-0.75, 3.2), (-0.75, 3.2))
    c.set_title(r"(c) a cone: $\mathbf{x}\in S,\lambda\geq 0\Rightarrow\lambda\mathbf{x}\in S$",
                fontsize=11)

    # (d) conic hull of two points
    v1 = np.array([2.0, 0.55])
    v2 = np.array([0.7, 1.9])
    wedge2 = np.array([[0, 0], v1 / np.linalg.norm(v1) * 6,
                       v2 / np.linalg.norm(v2) * 6])
    d.add_patch(Polygon(wedge2, closed=True, fc=SET_FACE, ec=SET_EDGE,
                        lw=1.6, alpha=0.75))
    for v, name in ((v1, r"$\mathbf{x}_1$"), (v2, r"$\mathbf{x}_2$")):
        d.annotate("", xy=v, xytext=(0, 0),
                   arrowprops=dict(arrowstyle="->", color=SET_EDGE, lw=2.0))
        d.plot([v[0]], [v[1]], "o", color=ACCENT, ms=6, zorder=6)
        d.text(v[0] + 0.14, v[1] - 0.26, name, fontsize=12, color=ACCENT)
    comb = 1.55 * v1 + 0.28 * v2
    d.annotate("", xy=comb, xytext=(0, 0),
               arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.0))
    d.text(comb[0] - 1.5, comb[1] - 0.42,
           r"$\lambda_1\mathbf{x}_1+\lambda_2\mathbf{x}_2$",
           color=ACCENT, fontsize=11)
    # the convex hull (segment) for contrast
    d.plot([v1[0], v2[0]], [v1[1], v2[1]], color=ACCENT2, lw=2.4)
    d.text(1.72, 1.62, r"$\mathrm{conv}(S)$", color=ACCENT2, fontsize=12)
    d.text(2.35, 2.75, r"$\mathrm{cone}(S)$", color=SET_EDGE, fontsize=12)
    d.plot([0], [0], "o", color="black", ms=5, zorder=6)
    axes_cross(d, (-0.6, 3.6), (-0.6, 3.6))
    clean(d, (-0.6, 3.7), (-0.6, 3.7))
    d.set_title(r"(d) conic hull vs. convex hull", fontsize=11)

    fig.tight_layout()
    save(fig, "fig-convex-set-hull-cone.png")


# ===========================================================================
# 3. Three kinds of combination: affine / convex / conic
# ===========================================================================
def fig_combinations():
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 4.3))
    x = np.array([1.0, 0.55])
    y = np.array([2.2, 1.85])
    d = y - x

    titles = [r"affine: $\theta\mathbf{x}+(1-\theta)\mathbf{y},\ \theta\in\mathbb{R}$",
              r"convex: $\theta\mathbf{x}+(1-\theta)\mathbf{y},\ \theta\in[0,1]$",
              r"conic: $\theta_1\mathbf{x}+\theta_2\mathbf{y},\ \theta_i\geq 0$"]

    for ax, title, kind in zip(axes, titles, ("affine", "convex", "conic")):
        if kind == "affine":
            t = np.array([-1.6, 2.6])
            line = x + np.outer(t, d)
            ax.plot(line[:, 0], line[:, 1], color=ACCENT, lw=2.2)
        elif kind == "convex":
            ax.plot([x[0], y[0]], [x[1], y[1]], color=ACCENT, lw=2.8)
        else:
            big = 7.0
            wedge = np.array([[0, 0],
                              x / np.linalg.norm(x) * big,
                              y / np.linalg.norm(y) * big])
            ax.add_patch(Polygon(wedge, closed=True, fc=SET_FACE,
                                 ec=ACCENT, lw=1.6, alpha=0.8))
            for v in (x, y):
                ax.annotate("", xy=v, xytext=(0, 0),
                            arrowprops=dict(arrowstyle="->", color=SET_EDGE,
                                            lw=1.8))

        ax.plot([x[0], y[0]], [x[1], y[1]], "o", color="black", ms=6, zorder=6)
        ax.text(x[0] - 0.05, x[1] - 0.34, r"$\mathbf{x}$", fontsize=13)
        ax.text(y[0] + 0.1, y[1] - 0.1, r"$\mathbf{y}$", fontsize=13)
        ax.plot([0], [0], "o", color=GREY, ms=4.5)
        ax.text(-0.32, -0.3, r"$\mathbf{0}$", fontsize=11, color=GREY)
        axes_cross(ax, (-1.0, 3.6), (-1.0, 3.6))
        clean(ax, (-1.05, 3.7), (-1.05, 3.7))
        ax.set_title(title, fontsize=11)

    fig.tight_layout()
    save(fig, "fig-three-combinations.png")


# ===========================================================================
# 4. Separation and supporting hyperplanes
# ===========================================================================
def fig_separation():
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(13, 4.4))

    # (a) separating a point from a convex set
    C = convex_hull(blob(0.0, 0.0, 1.0, 0.18, seed=3))
    a.add_patch(Polygon(C, closed=True, fc=SET_FACE, ec=SET_EDGE, lw=1.8))
    a.text(-0.22, -0.1, r"$C$", fontsize=14, color=SET_EDGE)
    yp = np.array([2.15, 1.05])
    a.plot([yp[0]], [yp[1]], "o", color=ACCENT, ms=7, zorder=6)
    a.text(yp[0] + 0.1, yp[1], r"$\mathbf{y}\notin C$", fontsize=12, color=ACCENT)

    # canonical construction: p = y - P_C(y), the hyperplane sits strictly
    # between C and y so that it never cuts through C
    zc = nearest_on_polygon(C, yp)
    p = (yp - zc) / np.linalg.norm(yp - zc)
    alpha = np.max(C @ p)               # sup of p^T x over C
    beta = 0.5 * (alpha + p @ yp)       # strictly between C and y
    tt = np.linspace(-2.6, 2.6, 2)
    perp = np.array([-p[1], p[0]])
    base = p * beta
    hp = base + np.outer(tt, perp)
    a.plot(hp[:, 0], hp[:, 1], color="black", lw=1.8)
    a.plot([zc[0]], [zc[1]], "o", color=GREY, ms=5, zorder=6)
    a.plot([zc[0], yp[0]], [zc[1], yp[1]], color=GREY, lw=1.0, ls=":")
    a.annotate("", xy=base + p * 0.7, xytext=base,
               arrowprops=dict(arrowstyle="->", color=ACCENT2, lw=2.0))
    a.text(*(base + p * 0.8 + np.array([0.04, 0.02])), r"$\mathbf{p}$",
           fontsize=13, color=ACCENT2)
    a.text(1.35, -1.25, r"$\mathbf{p}^\top\mathbf{x}\leq\alpha<\mathbf{p}^\top\mathbf{y}$",
           fontsize=11, ha="center")
    clean(a, (-1.6, 3.1), (-1.9, 2.2))
    a.set_title("(a) separating a point from a convex set", fontsize=11)

    # (b) separating two convex sets
    C1 = convex_hull(blob(-1.15, 0.05, 0.95, 0.16, seed=5))
    C2 = convex_hull(blob(1.35, 0.15, 0.85, 0.16, seed=11))
    b.add_patch(Polygon(C1, closed=True, fc=SET_FACE, ec=SET_EDGE, lw=1.8))
    b.add_patch(Polygon(C2, closed=True, fc="#d9e9d5", ec=ACCENT2, lw=1.8))
    b.text(-1.25, -0.06, r"$C_1$", fontsize=14, color=SET_EDGE)
    b.text(1.25, -0.06, r"$C_2$", fontsize=14, color=ACCENT2)
    b.plot([0.13, 0.13], [-1.75, 1.85], color="black", lw=1.8)
    b.annotate("", xy=(0.85, 1.45), xytext=(0.13, 1.45),
               arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.0))
    b.text(0.9, 1.38, r"$\mathbf{p}$", fontsize=12, color=ACCENT)
    b.text(0.13, -2.05, r"$\mathbf{p}^\top\mathbf{x}\leq\mathbf{p}^\top\mathbf{y}$"
           "\n" r"$\forall\,\mathbf{x}\in C_1,\ \mathbf{y}\in C_2$",
           fontsize=10.5, ha="center", va="top")
    clean(b, (-2.6, 2.6), (-2.9, 2.1))
    b.set_title("(b) separating two disjoint convex sets", fontsize=11)

    # (c) supporting hyperplane at a boundary point
    C3 = convex_hull(blob(0.0, 0.0, 1.15, 0.15, seed=4))
    c.add_patch(Polygon(C3, closed=True, fc=SET_FACE, ec=SET_EDGE, lw=1.8))
    c.text(-0.15, -0.15, r"$C$", fontsize=14, color=SET_EDGE)
    # pick the boundary vertex farthest along direction u
    u = np.array([0.75, 0.66])
    u = u / np.linalg.norm(u)
    x0 = C3[np.argmax(C3 @ u)]
    perp = np.array([-u[1], u[0]])
    seg = np.outer(np.linspace(-2.0, 2.0, 2), perp) + x0
    c.plot(seg[:, 0], seg[:, 1], color="black", lw=1.8)
    c.plot([x0[0]], [x0[1]], "o", color=ACCENT, ms=7, zorder=6)
    c.text(x0[0] - 2.05, x0[1] + 0.55, r"$\mathbf{x}_0\in\mathrm{bd}(C)$",
           fontsize=12, color=ACCENT)
    c.annotate("", xy=x0 + u * 0.8, xytext=x0,
               arrowprops=dict(arrowstyle="->", color=ACCENT2, lw=2.0))
    c.text(*(x0 + u * 0.9), r"$\mathbf{p}$", fontsize=12, color=ACCENT2)
    c.text(0.0, -2.05, r"$\mathbf{p}^\top\mathbf{x}\leq\mathbf{p}^\top\mathbf{x}_0"
           r"\quad\forall\,\mathbf{x}\in C$", fontsize=11, ha="center")
    clean(c, (-2.0, 2.6), (-2.4, 2.4))
    c.set_title("(c) supporting hyperplane", fontsize=11)

    fig.tight_layout()
    save(fig, "fig-separation-supporting.png")


# ===========================================================================
# 5. The second projection theorem: the obtuse-angle condition
# ===========================================================================
def fig_projection():
    fig, ax = plt.subplots(figsize=(7.2, 6.0))

    C = convex_hull(blob(0.0, 0.0, 1.25, 0.14, seed=9))
    ax.add_patch(Polygon(C, closed=True, fc=SET_FACE, ec=SET_EDGE, lw=1.9))
    ax.text(-0.65, -0.65, r"$C$", fontsize=16, color=SET_EDGE)

    xp = np.array([2.35, 1.75])
    # projection = nearest hull point (refined along the boundary)
    bd = np.vstack([C, C[:1]])
    best, bestd = None, np.inf
    for i in range(len(bd) - 1):
        p0, p1 = bd[i], bd[i + 1]
        for t in np.linspace(0, 1, 400):
            q = p0 + t * (p1 - p0)
            dd = np.linalg.norm(q - xp)
            if dd < bestd:
                bestd, best = dd, q
    z = best

    yp = C[np.argmin([np.linalg.norm(v - np.array([-1.0, 0.65])) for v in C])]
    yp = 0.55 * yp + 0.45 * np.array([-0.15, -0.1])

    ax.plot([xp[0]], [xp[1]], "o", color=ACCENT, ms=8, zorder=7)
    ax.text(xp[0] + 0.1, xp[1], r"$\mathbf{x}$", fontsize=15, color=ACCENT)
    ax.plot([z[0]], [z[1]], "o", color="black", ms=8, zorder=7)
    ax.text(z[0] + 0.12, z[1] - 0.16, r"$\mathbf{z}=P_C(\mathbf{x})$", fontsize=13)
    ax.plot([yp[0]], [yp[1]], "o", color=ACCENT2, ms=8, zorder=7)
    ax.text(yp[0] - 0.12, yp[1] - 0.33, r"$\mathbf{y}\in C$", fontsize=13,
            color=ACCENT2)

    ax.annotate("", xy=xp, xytext=z,
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.2))
    ax.annotate("", xy=yp, xytext=z,
                arrowprops=dict(arrowstyle="->", color=ACCENT2, lw=2.2))
    ax.plot([z[0], yp[0]], [z[1], yp[1]], color=ACCENT2, lw=0)

    # angle arc between (x-z) and (y-z)
    a1 = np.degrees(np.arctan2(*(xp - z)[::-1]))
    a2 = np.degrees(np.arctan2(*(yp - z)[::-1]))
    lo, hi = sorted([a1, a2])
    if hi - lo > 180:
        lo, hi = hi, lo + 360
    ax.add_patch(Arc(z, 1.15, 1.15, angle=0, theta1=lo, theta2=hi,
                     color=GREY, lw=1.6))
    mid = np.radians((lo + hi) / 2)
    ax.text(z[0] + 0.78 * np.cos(mid), z[1] + 0.78 * np.sin(mid),
            r"$\geq 90^\circ$", fontsize=12, color=GREY, ha="center")

    # supporting hyperplane at z, orthogonal to x - z
    n = (xp - z) / np.linalg.norm(xp - z)
    perp = np.array([-n[1], n[0]])
    seg = np.outer(np.linspace(-1.9, 1.9, 2), perp) + z
    ax.plot(seg[:, 0], seg[:, 1], color="black", lw=1.4, ls="--", alpha=0.8)

    ax.text(0.5, -2.45,
            r"$(\mathbf{x}-\mathbf{z})^\top(\mathbf{y}-\mathbf{z})\leq 0"
            r"\quad\forall\,\mathbf{y}\in C$",
            fontsize=14, ha="center")
    clean(ax, (-2.3, 3.5), (-2.9, 2.7))
    ax.set_title("The second projection theorem", fontsize=12)

    fig.tight_layout()
    save(fig, "fig-projection-obtuse-angle.png")


# ===========================================================================
# 6. Optimality condition over a convex set
# ===========================================================================
def fig_optimality():
    fig, ax = plt.subplots(figsize=(7.6, 6.2))

    C = convex_hull(blob(0.0, 0.0, 1.4, 0.13, seed=13))
    ax.add_patch(Polygon(C, closed=True, fc=SET_FACE, ec=SET_EDGE, lw=1.9,
                         zorder=2))
    ax.text(-0.05, -0.75, r"$C$", fontsize=16, color=SET_EDGE, zorder=4)

    # f(x) = ||x - center||^2 with the unconstrained minimizer outside C, so
    # the constrained optimum x* is the point of C closest to center.
    center = np.array([3.2, 2.5])
    xs = nearest_on_polygon(C, center)         # x* on the boundary
    r0 = np.linalg.norm(xs - center)

    # level curves: the one through x* is tangent to C, the rest enclose it
    th = np.linspace(0, 2 * np.pi, 400)
    for r in (r0, r0 + 0.6, r0 + 1.25):
        ax.plot(center[0] + r * np.cos(th), center[1] + r * np.sin(th),
                color=GREY, lw=0.9, ls=":", zorder=1)
    ax.plot([center[0]], [center[1]], "x", color=GREY, ms=9, mew=2, zorder=3)
    ax.text(center[0] + 0.18, center[1] + 0.1,
            "unconstrained\nminimizer of $f$", fontsize=9.5, color=GREY,
            va="center")

    # ∇f(x*) = 2(x* - center) points away from the level-set centre, i.e.
    # into C -- exactly why every feasible direction makes an acute angle
    grad = (xs - center) / r0 * 1.5

    ax.plot([xs[0]], [xs[1]], "o", color=ACCENT, ms=9, zorder=7)
    ax.text(xs[0] + 0.16, xs[1] + 0.12, r"$\mathbf{x}^*$", fontsize=15,
            color=ACCENT)
    ax.annotate("", xy=xs + grad, xytext=xs,
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.6,
                                shrinkA=0, shrinkB=0), zorder=8)
    gperp = np.array([-grad[1], grad[0]]) / np.linalg.norm(grad)
    ax.text(*(xs + grad * 0.80 - gperp * 0.30), r"$\nabla f(\mathbf{x}^*)$",
            fontsize=13, color=ACCENT, zorder=8, ha="center", va="center")

    # feasible directions x - x* for a few x in C
    targets = [C[np.argmax(C @ np.array(d))]
               for d in [(-1.0, 0.45), (-1.0, -0.5), (-0.1, -1.0)]]
    for t in targets:
        ax.annotate("", xy=t, xytext=xs,
                    arrowprops=dict(arrowstyle="->", color=ACCENT2, lw=1.7,
                                    alpha=0.9), zorder=5)
        ax.plot([t[0]], [t[1]], "o", color=ACCENT2, ms=5.5, zorder=6)
    ax.text(-0.1, -2.0, r"feasible directions $\mathbf{x}-\mathbf{x}^*$",
            fontsize=12.5, color=ACCENT2, ha="center")

    # the supporting hyperplane orthogonal to the gradient
    n = grad / np.linalg.norm(grad)
    perp = np.array([-n[1], n[0]])
    seg = np.outer(np.linspace(-2.1, 2.1, 2), perp) + xs
    ax.plot(seg[:, 0], seg[:, 1], color="black", lw=1.3, ls="--", alpha=0.75)

    # angle marker
    a1 = np.degrees(np.arctan2(*grad[::-1]))
    a2 = np.degrees(np.arctan2(*(targets[2] - xs)[::-1]))
    lo, hi = sorted([a1, a2])
    if hi - lo > 180:
        lo, hi = hi, lo + 360
    ax.add_patch(Arc(xs, 1.7, 1.7, theta1=lo, theta2=hi, color=GREY, lw=1.5))
    mid = np.radians((lo + hi) / 2)
    ax.text(xs[0] + 1.12 * np.cos(mid), xs[1] + 1.12 * np.sin(mid),
            r"$\leq 90^\circ$", fontsize=11.5, color=GREY, ha="center")

    ax.text(0.6, -3.0,
            r"$\nabla f(\mathbf{x}^*)^\top(\mathbf{x}-\mathbf{x}^*)\geq 0"
            r"\quad\forall\,\mathbf{x}\in C$", fontsize=14, ha="center")
    clean(ax, (-2.4, 4.6), (-3.4, 3.4))
    ax.set_title("Stationarity over a convex set", fontsize=12)

    fig.tight_layout()
    save(fig, "fig-optimality-convex-set.png")


if __name__ == "__main__":
    fig_subgradient()
    fig_convex_sets()
    fig_combinations()
    fig_separation()
    fig_projection()
    fig_optimality()
