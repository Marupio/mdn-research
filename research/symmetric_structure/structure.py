"""Transposition as a conjugation: symmetric parts, norms and prime factors.

Every finite grid equals P + Q*X for unique grids P and Q that are symmetric
under exchanging the axes, and every symmetric grid is an integer polynomial
in the single diagonal cell T = XY. This module computes that decomposition
and checks the factorisations (X-a)(Y-a) = XY - a(10-a). Grids are dicts of
integer digits; equality is equality of carried displays. No value is given
to either positional shift.
"""

from collections import defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fraction_fractals"))

from fractals import canonical

BASE = 10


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


def transpose(grid):
    return {(y, x): value for (x, y), value in grid.items()}


def same_number(left, right, base=BASE):
    """Carry equality of two finite grids."""
    return canonical(add(left, right, -1), base) == {}


def single_cell(x, y, value=1):
    return {(x, y): value} if value else {}


def shifted_axis_cell(axis, offset):
    """The grid X - offset (axis 'X') or Y - offset (axis 'Y')."""
    cell = single_cell(1, 0) if axis == "X" else single_cell(0, 1)
    return add(cell, single_cell(0, 0, -offset))


def reduce_pair(pair, base=BASE):
    """Rewrite X^2 as base*X - T until at most one X remains.

    `pair` maps (power of X, power of T) to an integer coefficient.
    """
    pending = defaultdict(int, pair)
    while True:
        high = [key for key in pending if key[0] >= 2 and pending[key]]
        if not high:
            return {key: value for key, value in pending.items() if value}
        power, diagonal = max(high)
        value = pending.pop((power, diagonal))
        pending[(power - 1, diagonal)] += base * value
        pending[(power - 2, diagonal + 1)] -= value


def decompose(grid, base=BASE):
    """Return (P, Q): coefficient maps {power of T: integer} with grid = P(T) + Q(T)*X.

    Uses X^i Y^j = T^min(i,j) * X^(i-j) or T^j * (base - X)^(j-i); negative
    coordinates only lower the power of T.
    """
    total = defaultdict(int)
    for (x, y), value in grid.items():
        diagonal = min(x, y)
        excess = abs(x - y)
        if x >= y:
            term = {(excess, diagonal): value}
        else:
            term = {(0, diagonal): value}
            for _ in range(excess):
                stepped = defaultdict(int)
                for (power, d), v in term.items():
                    stepped[(power, d)] += base * v
                    stepped[(power + 1, d)] -= v
                term = stepped
        for key, v in reduce_pair(term, base).items():
            total[key] += v
    symmetric = {d: v for (power, d), v in total.items() if power == 0 and v}
    slanted = {d: v for (power, d), v in total.items() if power == 1 and v}
    return symmetric, slanted


def rebuild(symmetric, slanted):
    """Grid of P(T) + Q(T)*X from the two coefficient maps."""
    grid = {}
    for diagonal, value in symmetric.items():
        grid = add(grid, single_cell(diagonal, diagonal, value))
    for diagonal, value in slanted.items():
        grid = add(grid, single_cell(diagonal + 1, diagonal, value))
    return grid


def norm(grid):
    """Grid times its transpose: always a symmetric number."""
    return multiply(grid, transpose(grid))


def is_symmetric_number(grid, base=BASE):
    return decompose(grid, base)[1] == {}


def digit_total(grid):
    """Sum of all digits. A carry removes ten and adds two, so it changes by eight."""
    return sum(grid.values())


def checkerboard_total(grid):
    """Digits added with sign + on even anti-diagonals and - on odd ones.

    A carry removes ten from one colour and adds two to the other: a change of twelve.
    """
    return sum(value if (x + y) % 2 == 0 else -value for (x, y), value in grid.items())
