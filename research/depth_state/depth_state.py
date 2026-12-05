"""The cascade depth as the hidden state of a mixed product.

For products of X and Y tenths at a common term count n, every digit of the
carried display is a function of n. This module tabulates how often each
digit appears as n runs through a full display cycle, checks the identity
that makes the Y tenth a far-end copy of the X tenth, and shows how a
difference that is invisible at the centre is brought there by multiplying
with a boundary shift. Only integer digits, positions and carries are used.
"""

from collections import Counter, defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "general_products"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fraction_fractals"))

from fractals import canonical
from periods import local_window, period_certificate, raw_coefficient


def x_tenth(terms):
    """Raw grid of 0.1X with `terms` cells."""
    return {(-1 - i, i): (-1) ** i for i in range(terms)}


def y_tenth(terms):
    """Raw grid of 0.1Y with `terms` cells."""
    return {(i, -1 - i): (-1) ** i for i in range(terms)}


def add(left, right, factor=1):
    total = defaultdict(int, left)
    for position, value in right.items():
        total[position] += factor * value
    return {position: value for position, value in total.items() if value}


def multiply(left, right):
    product = defaultdict(int)
    for (x1, y1), v1 in left.items():
        for (x2, y2), v2 in right.items():
            product[(x1 + x2, y1 + y2)] += v1 * v2
    return {position: value for position, value in product.items() if value}


def scale(grid, factor):
    return {position: value * factor for position, value in grid.items() if value * factor}


def diagonal_shift(grid, steps):
    """Multiply by q^steps, q = -Y/X: slide up-left `steps` cells with sign (-1)^steps."""
    sign = -1 if steps % 2 else 1
    return {(x - steps, y + steps): sign * value for (x, y), value in grid.items()}


def far_end_identity_holds(terms):
    """R_n = -q^(-n) L_n and L_n R_n = -q^(-n) L_n^2 as raw grids, with no carry."""
    left, right = x_tenth(terms), y_tenth(terms)
    slid = scale(diagonal_shift(left, -terms), -1)
    slid_square = scale(diagonal_shift(multiply(left, left), -terms), -1)
    return right == slid and multiply(left, right) == slid_square


def phase_windows(a, c, radius=5):
    """One carried window per step of the display cycle of L^a R^c."""
    period = period_certificate(a, c)["period"]
    start = 20 * period
    return [local_window(a, c, start + step, radius=radius) for step in range(period)]


def digit_distribution(windows, cell):
    """How many phases show each digit at `cell`."""
    return Counter(window.get(cell, 0) for window in windows)


def own_diagonal_residues(a, c, offset=0):
    """Counts of the raw coefficient modulo 10 at one cell of the lowest diagonal.

    The lowest anti-diagonal receives no carry, so this residue is the digit
    under every digit convention. Counts cover one full display cycle.
    """
    period = period_certificate(a, c)["period"]
    start = 20 * period + abs(offset)
    return Counter(raw_coefficient(a, c, start + step, offset) % 10 for step in range(period))


def is_uniform(counts):
    return len(counts) == 10 and len(set(counts.values())) == 1


def cells_identifying_phase(windows, cells):
    """True when the digits at `cells` differ between every two distinct phases."""
    distinct = len({tuple(sorted(window.items())) for window in windows})
    seen = len({tuple(window.get(cell, 0) for cell in cells) for window in windows})
    return seen == distinct


def revealed_window(terms, shift, limit):
    """Carried cells with x < limit of 100 * E^-1 * (F_n - F_(n+shift)).

    E^-1 = 1 - 10 R_n is itself built from the Y tenth. The two fuzzy numbers
    show the same phase when shift is a multiple of ten, yet this product
    shows q^shift - 1 at the centre.
    """
    first = multiply(x_tenth(terms), y_tenth(terms))
    second = multiply(x_tenth(terms + shift), y_tenth(terms + shift))
    inverse_boundary = add({(0, 0): 1}, scale(y_tenth(terms), -10))
    product = multiply(scale(inverse_boundary, 100), add(first, second, -1))
    return {(x, y): value for (x, y), value in canonical(product).items() if x < limit}
