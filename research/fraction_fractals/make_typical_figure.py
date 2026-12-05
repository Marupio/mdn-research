#!/usr/bin/env python3
"""Draw how full the place-by-row square is, for fractions and for typical streams.

Run from any directory: python3 research/fraction_fractals/make_typical_figure.py
Every point comes from the finite carry sweep in typical.py.
"""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path as Outline

from typical import (digit_counts, display, fraction_stream, occupied_by_side,
                     places_needed, random_stream, sqrt2_minus_one)

HERE = Path(__file__).resolve().parent
SURFACE = "#fcfcfb"
INK = "#1a1a19"
MUTED = "#6b6a66"
GRID = "#e6e4df"
RULE = "#b9b7b0"
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
SIDE = 1200
FIRST = 10


def share_curve(grid):
    totals = occupied_by_side(grid, SIDE)
    return [totals[n] / n ** 2 for n in range(FIRST, SIDE + 1)]


def style(axis):
    axis.set_facecolor(SURFACE)
    axis.tick_params(colors=MUTED, labelsize=9, length=0)
    for side in ("top", "right", "left"):
        axis.spines[side].set_visible(False)
    axis.spines["bottom"].set_color(RULE)
    axis.spines["bottom"].set_linewidth(0.8)
    axis.set_axisbelow(True)
    axis.grid(axis="y", color=GRID, linewidth=0.8)


def rounded_bar(figure, axis, centre, height, width, colour, radius_points=3.0):
    """Bar with a rounded data end and a square foot on the baseline."""
    box = axis.get_window_extent()
    x0, x1 = axis.get_xlim()
    y0, y1 = axis.get_ylim()
    rx = radius_points * figure.dpi / 72 * (x1 - x0) / box.width
    ry = radius_points * figure.dpi / 72 * (y1 - y0) / box.height
    lo, hi = centre - width / 2, centre + width / 2
    outline = Outline([(lo, 0), (lo, height - ry), (lo, height), (lo + rx, height),
                    (hi - rx, height), (hi, height), (hi, height - ry), (hi, 0), (lo, 0)],
                   [Outline.MOVETO, Outline.LINETO, Outline.CURVE3, Outline.CURVE3,
                    Outline.LINETO, Outline.CURVE3, Outline.CURVE3, Outline.LINETO,
                    Outline.CLOSEPOLY])
    axis.add_patch(PathPatch(outline, facecolor=colour, edgecolor="none"))


def main():
    places = places_needed(SIDE)
    random_grid = display(random_stream(1, places), SIDE)
    series = (("1/3", BLUE, share_curve(display(fraction_stream(1, 3, places), SIDE))),
              ("1/7", ORANGE, share_curve(display(fraction_stream(1, 7, places), SIDE))),
              ("random digits", AQUA, share_curve(random_grid)),
              ("√2 − 1", YELLOW, share_curve(display(sqrt2_minus_one(places), SIDE))))
    sides = list(range(FIRST, SIDE + 1))

    figure, (left, right) = plt.subplots(1, 2, figsize=(12.5, 4.8), facecolor=SURFACE,
                                         gridspec_kw={"width_ratios": (1.55, 1), "wspace": 0.2})
    style(left)
    left.axhline(0.9, color=RULE, linewidth=0.8)
    for name, colour, shares in series:
        left.plot(sides, shares, color=colour, linewidth=2, solid_capstyle="round",
                  solid_joinstyle="round", label=name)
        left.plot([SIDE], [shares[-1]], marker="o", markersize=8, color=colour,
                  markeredgecolor=SURFACE, markeredgewidth=2, linestyle="none")
    for name, _, shares in series[:2]:
        left.annotate(f"{name} · {shares[-1]:.0%}", (SIDE, shares[-1]), xytext=(9, 0),
                      textcoords="offset points", va="center", color=INK, fontsize=10)
    left.annotate("random digits and √2 − 1 · 90%", (SIDE, 0.9), xytext=(4, 9),
                  textcoords="offset points", ha="right", va="bottom", color=INK, fontsize=10)
    left.set_xscale("log")
    left.set_xlim(FIRST, 3300)
    left.set_ylim(0, 1)
    left.set_xticks([10, 30, 100, 300, 1000])
    left.set_xticklabels(["10", "30", "100", "300", "1,000"])
    left.minorticks_off()
    left.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 0.9, 1.0])
    left.set_yticklabels(["0", "20%", "40%", "60%", "80%", "90%", "100%"])
    left.set_xlabel("N, the number of places and of rows counted (log scale)", color=MUTED, fontsize=9)
    left.set_ylabel("cells showing a nonzero digit", color=MUTED, fontsize=9)
    left.set_title("Fractions empty out; typical streams stay nine-tenths full",
                   loc="left", color=INK, fontsize=12, pad=10)
    legend = left.legend(loc="lower left", frameon=False, fontsize=9, handlelength=1.6,
                         borderaxespad=0.6, labelcolor=INK)
    for handle in legend.get_lines():
        handle.set_linewidth(2)

    counts = digit_counts(random_grid, SIDE)
    style(right)
    right.set_xlim(-4.7, 5.7)
    right.set_ylim(0, 0.12)
    right.axhline(0.1, color=RULE, linewidth=0.8)
    right.set_xticks(range(-4, 6))
    right.set_xticklabels([str(d).replace("-", "−") for d in range(-4, 6)])
    right.set_yticks([0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12])
    right.set_yticklabels(["0", "2%", "4%", "6%", "8%", "10%", "12%"])
    right.set_xlabel("digit left in the cell", color=MUTED, fontsize=9)
    right.set_ylabel("share of the 1,200 × 1,200 cells", color=MUTED, fontsize=9)
    right.set_title("Random digits: every digit one time in ten",
                    loc="left", color=INK, fontsize=12, pad=10)
    figure.canvas.draw()
    for digit in range(-4, 6):
        rounded_bar(figure, right, digit, counts[digit] / SIDE ** 2, 0.5, BLUE)

    output = HERE / "figures" / "typical_density.png"
    figure.savefig(output, dpi=150, facecolor=SURFACE, bbox_inches="tight")
    plt.close(figure)
    print(output)


if __name__ == "__main__":
    main()
