"""Rebuild the two-panel figure with Matplotlib. Counting uses exact integers."""

from math import comb, pi, sin
from pathlib import Path
from matplotlib import pyplot as plt
from chance import candidates, total


def average(m, finite):
    """Fraction of all visits at each height across the indicated arrangements."""
    visits = [0]*(m+1)
    for r in range(1, m+1):
        if finite:
            profiles = [[comb(r, j) << (m-r) for j in range(r+1)]]
        else:
            profiles = (c for k in range(m-r+1) for c in candidates(m, r, k))
        for c in profiles:
            count = total(c)
            for j, v in enumerate(c):
                visits[j] += count*v
    n = sum(visits)
    return n >> m, [v/n for v in visits]


def figure():
    """Compare counted histograms with the proof's two mathematical reference shapes."""
    blue, red, ink = "#006e69", "#ad461d", "#183440"
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.1), layout="constrained")
    n, g = average(6, False)
    f, h = average(6, True)
    assert (n, f) == (1727668727693466, 161133954594272)
    a.set_title("64 links  /  exact mean visits", loc="left", pad=13)
    a.bar([j-.18 for j in range(7)], g, .36, color=blue, label="All solutions")
    a.bar([j+.18 for j in range(7)], h, .36, color=red, label="Finite only")
    a.set_xticks(range(7))
    a.set_xlabel("Height j, counting X steps")
    a.set_ylabel("Fraction of links")
    a.set_ylim(0, .41)
    a.legend(frameon=False, loc="upper center", ncol=2)
    m = 64
    x = [j/m for j in range(m+1)]
    b.set_title("Large lines  /  reference shapes only", loc="left", pad=13)
    b.plot(x, [2*sin(pi*t)**2 for t in x], color=blue, lw=2.6, label="Squared sine limit")
    b.plot(x, [m*comb(m, j)/2**m for j in range(m+1)], color=red, lw=2.4,
           label="Pascal row 64, scaled")
    b.set_xlabel("Height divided by m, with N = 2ᵐ links")
    b.set_ylabel("Density")
    b.set_xlim(0, 1)
    b.set_ylim(0, 8.8)
    b.legend(frameon=False, loc="upper center", ncol=2, fontsize=9)
    for ax in (a, b):
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, colors=ink, pad=5)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#dce4e3")
        ax.title.set_color(ink)
        ax.title.set_weight("bold")
    fig.savefig(Path(__file__).with_name("visits.png"), dpi=145)


if __name__ == "__main__":
    figure()
