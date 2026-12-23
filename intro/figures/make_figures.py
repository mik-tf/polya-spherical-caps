"""Draw the two figures of intro.md. Floating point; not part of any proof."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from scipy.special import lpmv

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm", "font.size": 10})
BLUE, RED, GREY = "#1f5a92", "#b5402a", "#777777"

fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.7))
t = np.linspace(0, 2 * np.pi, 400)
for ax, deg in zip(axes, (45, 90, 120)):
    R = np.radians(deg)
    col = RED if deg > 90 else BLUE
    ax.plot(np.cos(t), np.sin(t), color=GREY, lw=0.8)
    a = np.linspace(-R, R, 200)
    ax.fill(np.sin(a), np.cos(a), color=col, alpha=0.18, lw=0)
    ax.plot(np.sin(a), np.cos(a), color=col, lw=2.4)
    x, z = np.sin(R), np.cos(R)
    ax.plot(x * np.cos(t), z + 0.22 * x * np.sin(t), color=col, lw=1)
    ax.plot([0, 0], [0, 1], color="k", lw=0.8)
    ax.plot([0, x], [0, z], color="k", lw=0.8)
    a = np.linspace(0, R, 60)
    ax.plot(0.3 * np.sin(a), 0.3 * np.cos(a), color="k", lw=0.8)
    ax.text(0.44 * np.sin(R / 2), 0.44 * np.cos(R / 2), "$R$", ha="center", va="center")
    ax.set_title(f"$R={deg}^\\circ$", fontsize=10)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.15)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig1_caps.pdf")); plt.close(fig)

def w2(deg):
    c = np.cos(np.radians(deg))
    # first zero of P_nu(c) in nu
    nus = np.linspace(0.05, 12, 1200)
    v = lpmv(0, nus, c)
    i = np.nonzero(v[:-1] * v[1:] < 0)[0][0]
    nu = brentq(lambda n: lpmv(0, n, c), nus[i], nus[i + 1])
    return (1 - c) / 2 * nu * (nu + 1)

def w3(deg):
    T = np.radians(deg)
    return ((np.pi / T) ** 2 - 1) ** 1.5 * (2 * T - np.sin(2 * T)) / (6 * np.pi)

ts = brentq(lambda d: w3(d) - 1, 60, 100)
assert abs(w2(90) - 1) < 1e-9 and abs(ts - 83.19234415) < 1e-7
d = np.linspace(20, 120, 201)
fig, ax = plt.subplots(figsize=(6.4, 3.5))
ax.plot(d, [w2(x) for x in d], color=BLUE, lw=2)
ax.plot(d, w3(d), color=RED, lw=2, ls="--")
ax.axhline(1, color="k", lw=0.8)
ax.plot([90], [1], "o", color=BLUE); ax.plot([ts], [1], "s", color=RED)
ax.annotate("$90^\\circ$", (90, 1), (92, 1.06), color=BLUE)
ax.annotate("$83.19^\\circ$", (ts, 1), (70, 0.86), color=RED)
ax.text(24, w2(24) - 0.2, "sphere $S^2$", color=BLUE)
ax.text(30, w3(30) + 0.07, "sphere $S^3$", color=RED)
ax.set_xlabel("cap radius (degrees)"); ax.set_ylabel("Weyl estimate at the first tone")
ax.set_xlim(20, 120); ax.set_ylim(0, 2.3)
for k in ("top", "right"): ax.spines[k].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(HERE, "fig2_first_tone.pdf"))
print("T* =", ts, " S2 at 20,120:", w2(20), w2(120))
