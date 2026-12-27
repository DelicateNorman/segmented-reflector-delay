"""Illustration from physical facets. Plotted samples are not used as proof."""

import numpy as np
import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt
from physical import design

items = [tuple(map(float, c)) for c in design()]
navy, green, red, slate = "#152f48", "#007c70", "#c4502f", "#56728b"


def h(c, x):
    _, _, X, Y, a = c
    return Y + (a * a - (X - x) ** 2) / (2 * a)


def slope(c, x):
    p = (c[2] - x) / c[4]
    return (p - 1 / p) / 2


def setup(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(colors=slate, labelsize=9)
    ax.grid(alpha=0.18)
    ax.set_axisbelow(True)


fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4.8), layout="constrained")
for ax in (a, b):
    setup(ax)
a.set_title("A     Physical rays", loc="left", color=navy, fontweight="bold")
b.set_title(
    "B     Passage through the last bank", loc="left", color=navy, fontweight="bold"
)
for i, c in enumerate(items):
    xx = np.linspace(*c[:2], 17)
    col = red if i >= 129 else (navy if i == 128 else green)
    a.plot(xx, h(c, xx), lw=2, color=col, zorder=3)
    if (i < 128 and i % 16 == 4) or i == 128 or (i > 128 and i % 31 == 9):
        for x in np.linspace(*c[:2], 7)[1:-1] if i == 128 else [np.mean(c[:2])]:
            y, m = h(c, x), slope(c, x)
            a.plot([x, x, x + (6 - y) / m], [0, y, 6], color=col, alpha=0.52, lw=0.9)
a.scatter([2], [6], s=26, color=navy)
a.text(1.91, 6.08, "receiver", ha="right", color=navy)
a.set_xlabel("Aperture position x")
a.set_ylabel("Height y")
a.set_ylim(0, 6.6)
w = np.log(2)
ell = 0.45 * w / 128
s0 = np.arcsinh(3) - 0.91 * w + 64 * 1.03 * ell
t0 = 0.925 * w
grid = np.linspace(-2.4, 2.4, 501)
xx = 2 - 2 * np.exp(-t0 - grid * ell / 3)


def val(x, y):
    return (np.arcsinh((6 - y) / (2 - x)) - s0) / ell


for i in range(61, 68):
    c = items[i]
    for x in np.linspace(*c[:2], 7):
        yy = c[3] + slope(c, x) * (xx - c[2])
        b.plot(grid, val(xx, yy), color=green, alpha=0.56, lw=0.7)
    d = items[129 + i]
    x = np.linspace(*d[:2], 17)
    b.plot((-np.log((2 - x) / 2) - t0) * 3 / ell, val(x, h(d, x)), color=red, lw=3)
b.set(
    xlim=(-2.4, 2.4),
    ylim=(-2.1, 3.45),
    xlabel="Position relative to the focus section, in late facet widths",
    ylabel="Scaled viewing angle coordinate",
)
b.plot([], [], color=green, label="Early reflected rays")
b.plot([], [], color=red, lw=3, label="Late mirrors")
b.legend(loc="upper left", framealpha=0.95, fontsize=9)
fig.savefig("rays.png", dpi=160)
