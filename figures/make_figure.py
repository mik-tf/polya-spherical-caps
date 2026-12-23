"""Draw the figure of paper.md. Floating point; not part of any proof."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from scipy.special import lpmv

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm", "font.size": 10,
                     "pdf.fonttype": 42})


def w_s2(deg):
    """Weyl term of the cap on S^2 at its first Dirichlet eigenvalue."""
    c = np.cos(np.radians(deg))
    nus = np.linspace(0.05, 12, 1200)
    v = lpmv(0, nus, c)
    i = np.nonzero(v[:-1] * v[1:] < 0)[0][0]
    nu = brentq(lambda n: lpmv(0, n, c), nus[i], nus[i + 1])
    return (1 - c) / 2 * nu * (nu + 1)


def w_s3(deg):
    """The same on S^3, where the first eigenvalue is (pi/R)^2 - 1."""
    t = np.radians(deg)
    return ((np.pi / t) ** 2 - 1) ** 1.5 * (2 * t - np.sin(2 * t)) / (6 * np.pi)


t_star = brentq(lambda d: w_s3(d) - 1, 60, 100)
assert abs(w_s2(90) - 1) < 1e-9 and abs(t_star - 83.19234415) < 1e-7

d = np.linspace(20, 120, 201)
fig, ax = plt.subplots(figsize=(6.0, 3.3))
ax.plot(d, [w_s2(x) for x in d], color="#1f5a92", lw=2, label="$S^2$")
ax.plot(d, w_s3(d), color="#b5402a", lw=2, ls="--", label="$S^3$")
ax.axhline(1, color="k", lw=0.8)
ax.plot([90], [1], "o", color="#1f5a92")
ax.plot([t_star], [1], "s", color="#b5402a")
ax.annotate("$R=\\pi/2$", (90, 1), (94, 1.12), arrowprops={"arrowstyle": "-", "lw": 0.6})
ax.annotate("$R=T^*$", (t_star, 1), (62, 0.62), arrowprops={"arrowstyle": "-", "lw": 0.6})
ax.set_xlabel("cap radius $R$ (degrees)")
ax.set_ylabel("$W(\\lambda_1)$")
ax.set_xlim(20, 120)
ax.set_ylim(0, 2.3)
ax.legend(frameon=False)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig1_first_eigenvalue.pdf"), metadata={"CreationDate": None})
