"""Fable, 8 December 2026. Displays of pi, tau and e entered as decimal streams.

Each constant's fractional decimal digits are entered on the X fraxis and
carried into the digits -4..5, first with 10 = X + Y and then with
10 = X + Y + Z. Every result printed here is a finite measurement on one
named number. The whole part sits at unity and cannot reach the cells
measured: carries only move towards lower decimal places.

Run from the repository root:
    python3 brainstorming/constants/constants.py
"""
from math import comb, log10
from pathlib import Path
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap
from mpmath import mp
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "research" / "fraction_fractals"))
from typical import display, places_needed, random_stream  # noqa: E402

BASE, LOW = 10, -4
SIDE_2D, SIDE_3D, SHOWN, MARGIN, EXTRA = 600, 81, 81, 40, 30
SURFACE, INK, MUTED = "#fcfcfb", "#1a1a19", "#6b6a66"


def fractional_digits(name, places):
    """Decimal digits after the point of pi, tau or e."""
    mp.dps = places + 30
    value = {"pi": mp.pi, "tau": 2 * mp.pi, "e": mp.e}[name]
    scaled = int(mp.floor((value - mp.floor(value)) * mp.mpf(10) ** places))
    return [int(c) for c in str(scaled).zfill(places)]


def places_needed_3d(side, margin=MARGIN):
    """Entry length after which the side-cube no longer changes, by the 2D reasoning."""
    top = 3 * (side - 1)
    largest = comb(top, side - 1) * comb(2 * (side - 1), side - 1)
    return side + int(log10(largest)) + 1 + margin


def display_3d(digits, side):
    """Carried digits cube[s][y][z] of a finite X-fraxis entry with 10 = X + Y + Z."""
    ranks = np.add.outer(np.arange(side), np.arange(side))
    row_choices = np.array([[comb(y + z, y) * (-1) ** (y + z) for z in range(side)]
                            for y in range(side)], dtype=object)
    carry = np.zeros((side, side), dtype=object)
    cube = np.empty((side, side, side), dtype=np.int8)
    for s in reversed(range(len(digits))):
        weights = np.array([comb(s + t, t) for t in range(2 * side - 1)], dtype=object)
        incoming = digits[s] * weights[ranks] * row_choices + carry
        incoming[1:, :] += carry[:-1, :]
        incoming[:, 1:] += carry[:, :-1]
        carry = (incoming - LOW) // BASE
        if s < side:
            cube[s] = incoming - BASE * carry
    return cube


def summary(cells):
    """Occupied share, rarest and commonest digit shares, chi-square against ten equal digits."""
    values, counts = np.unique(cells, return_counts=True)
    table = dict(zip(values.tolist(), counts.tolist()))
    counts = np.array([table.get(d, 0) for d in range(LOW, LOW + BASE)])
    expected = cells.size / BASE
    return (1 - table.get(0, 0) / cells.size, counts.min() / cells.size,
            counts.max() / cells.size, float(((counts - expected) ** 2 / expected).sum()))


def streams(places):
    """The three constants and a random control, each as a list of decimal digits."""
    named = {name: fractional_digits(name, places) for name in ("pi", "tau", "e")}
    named["random, seed 1"] = random_stream(1, places)
    return named


def measure():
    """Measure both displays, confirm they have settled, and return the grids to draw."""
    places_2d, places_3d = places_needed(SIDE_2D), places_needed_3d(SIDE_3D)
    longest = max(places_2d, places_3d) + EXTRA
    drawn = {}
    print(f"two directions: {SIDE_2D} x {SIDE_2D} cells from {places_2d} decimal places")
    print(f"three directions: {SIDE_3D}^3 cells from {places_3d} decimal places")
    print("chi-square against ten equal digits; cells of one display are not "
          "independent samples, so it is a rough guide only")
    for name, digits in streams(longest).items():
        flat = np.array(display(digits[:places_2d], SIDE_2D), dtype=np.int8)
        cube = display_3d(digits[:places_3d], SIDE_3D)
        longer_flat = np.array(display(digits[:places_2d + EXTRA], SIDE_2D), dtype=np.int8)
        longer_cube = display_3d(digits[:places_3d + EXTRA], SIDE_3D)
        assert np.array_equal(flat, longer_flat), f"{name}: 2D display not settled"
        assert np.array_equal(cube, longer_cube), f"{name}: 3D display not settled"
        assert np.array_equal(cube[:, :, 0], flat[:SIDE_3D, :SIDE_3D].T), f"{name}: z=0 face"
        assert np.array_equal(cube[:, 0, :], flat[:SIDE_3D, :SIDE_3D].T), f"{name}: y=0 face"
        for label, cells in (("2D", flat), ("3D", cube), ("3D off the unity planes", cube[:, 1:, 1:])):
            share, rarest, commonest, chi = summary(cells)
            print(f"{name:15s} {label:24s} occupied {share:7.2%}  "
                  f"digit shares {rarest:6.2%} to {commonest:6.2%}  chi-square {chi:5.1f}")
        drawn[name] = (flat, cube)
    print(f"Every display is unchanged by {EXTRA} further decimal places, "
          "and both unity-plane faces of each cube equal the 2D display.")
    return drawn


def draw(drawn):
    """One figure: the three constants in two directions, a third for contrast, two 3D sections."""
    third = np.array(display([3] * places_needed(SHOWN), SHOWN), dtype=np.int8)
    panels = (
        ("π − 3 = 0.14159…", drawn["pi"][0][:SHOWN, :SHOWN]),
        ("τ − 6 = 0.28318…", drawn["tau"][0][:SHOWN, :SHOWN]),
        ("e − 2 = 0.71828…", drawn["e"][0][:SHOWN, :SHOWN]),
        ("For contrast: 1/3 = 0.33333…", third),
        ("π in three directions, section z = 1", drawn["pi"][1][:, :, 1].T),
        ("e in three directions, section z = 1", drawn["e"][1][:, :, 1].T),
    )
    colours = LinearSegmentedColormap.from_list(
        "digit", ["#1f4e9c", "#6f9bd8", "#f0efec", "#e08a7c", "#b3261e"])
    norm = BoundaryNorm([v - 0.5 for v in range(-5, 7)], colours.N)
    figure, axes = plt.subplots(2, 3, figsize=(13.5, 9.6), facecolor=SURFACE)
    for axis, (title, grid) in zip(axes.flat, panels):
        image = axis.imshow(grid, origin="lower", cmap=colours, norm=norm,
                            interpolation="nearest", aspect="equal")
        axis.set_title(title, loc="left", color=INK, fontsize=12, pad=8)
        axis.set_xlabel("decimal place − 1", color=MUTED, fontsize=9)
        axis.set_ylabel("row above the X axis (y)", color=MUTED, fontsize=9)
        axis.set_xticks(range(0, SHOWN, 27))
        axis.set_yticks(range(0, SHOWN, 27))
        axis.tick_params(colors=MUTED, labelsize=8, length=2)
        for spine in axis.spines.values():
            spine.set_visible(False)
    figure.suptitle("π, τ and e entered on the X fraxis and carried into the digits −4…5",
                    x=0.06, ha="left", color=INK, fontsize=15, fontweight="bold")
    bar = figure.colorbar(image, ax=axes, ticks=range(-4, 6), fraction=0.025, pad=0.02)
    bar.set_label("digit after carrying", color=MUTED, fontsize=9)
    bar.ax.tick_params(colors=MUTED, labelsize=8, length=0)
    bar.outline.set_visible(False)
    bar.ax.set_ylim(-4.5, 5.5)
    output = HERE / "constants.png"
    figure.savefig(output, dpi=130, facecolor=SURFACE, bbox_inches="tight")
    print(output)


if __name__ == "__main__":
    draw(measure())
