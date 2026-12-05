#!/usr/bin/env python3
"""Draw the carried displays of 1/3, 1/7 and sqrt(2)-1 on the X fraxis.

Run from any directory: python3 research/fraction_fractals/make_figure.py
Digits are those of the finite carry sweep, not of the prediction formula.
"""

from math import isqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap

from fractals import canonical, decimal_digits, x_fraction

HERE = Path(__file__).resolve().parent
SURFACE = "#fcfcfb"
INK = "#1a1a19"
MUTED = "#6b6a66"
PLACES = 150
ROWS = 27
COLUMNS = 84


def sqrt2_minus_one_digits(places):
    text = str(isqrt(2 * 10 ** (2 * places)))
    return [int(c) for c in text[1:places + 1]]


def display_rows(digits):
    grid = canonical(x_fraction(digits, ROWS + 1))
    return [[grid.get((x, y), 0) for x in range(-COLUMNS, 0)] for y in range(ROWS)]


def main():
    panels = (
        ("1/3 = 0.333…X: triangles of side 3, 9, 27 (Pascal's triangle modulo 3)",
         decimal_digits(1, 3, PLACES)),
        ("1/7 = 0.142857…X: triangles of side 7; rows 1–6 repeat every 42 cells",
         decimal_digits(1, 7, PLACES)),
        ("√2 − 1 = 0.41421…X: no repeating block in any row",
         sqrt2_minus_one_digits(PLACES)),
    )
    colours = LinearSegmentedColormap.from_list(
        "digit", ["#1f4e9c", "#6f9bd8", "#f0efec", "#e08a7c", "#b3261e"])
    norm = BoundaryNorm([v - 0.5 for v in range(-5, 7)], colours.N)
    figure, axes = plt.subplots(len(panels), 1, figsize=(13, 13.5), facecolor=SURFACE)
    for axis, (title, digits) in zip(axes, panels):
        image = axis.imshow(display_rows(digits), origin="lower", cmap=colours, norm=norm,
                            extent=(-COLUMNS - 0.5, -0.5, -0.5, ROWS - 0.5),
                            interpolation="nearest", aspect="equal")
        axis.set_title(title, loc="left", color=INK, fontsize=12, pad=8)
        axis.set_xlabel("x (cells left of unity)", color=MUTED, fontsize=9)
        axis.set_ylabel("y (rows above the X axis)", color=MUTED, fontsize=9)
        axis.set_xticks(range(-81, 0, 9))
        axis.set_yticks(range(0, ROWS, 9))
        axis.tick_params(colors=MUTED, labelsize=8, length=2)
        for spine in axis.spines.values():
            spine.set_visible(False)
        axis.set_facecolor(SURFACE)
    bar = figure.colorbar(image, ax=axes, ticks=range(-4, 6), fraction=0.025, pad=0.02)
    bar.set_label("digit after carrying into −4…5", color=MUTED, fontsize=9)
    bar.ax.tick_params(colors=MUTED, labelsize=8, length=0)
    bar.outline.set_visible(False)
    bar.ax.set_ylim(-4.5, 5.5)
    output = HERE / "figures" / "fraction_fractals.png"
    figure.savefig(output, dpi=130, facecolor=SURFACE, bbox_inches="tight")
    print(output)


if __name__ == "__main__":
    main()
