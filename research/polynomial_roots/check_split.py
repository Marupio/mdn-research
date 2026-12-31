"""Check the binary square-root experiment on whole finite grids."""

from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import sys

import numpy as np
from sympy import Poly, ZZ, symbols

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.carry_geometry.carries import capacity, frontiers
from research.forward_completion.windows import add, multiply, sweep


U, V, Y = symbols("U V Y")
ORIGIN = (0, 0, 0)
OLD_CELLS = {(2, 0), (0, 2), (3, 0), (0, 3), (4, 1), (3, 2),
             (2, 3), (1, 4), (4, 2), (2, 4), (4, 3), (3, 4)}


def split_x(grid):
    """Send X to U+V, registering each old cell in the finer grid."""
    fine = {}
    for (x, y), digit in grid.items():
        for u in range(x + 1):
            fine[u, x - u, y] = digit * comb(x, u)
    return fine


def normal(grid):
    """Return the exact, V-free binary carry class of a complete display."""
    raw = Poly.from_dict(grid, (U, V, Y), domain=ZZ).as_expr()
    return Poly(raw.subs(V, 2 - U - Y), U, Y, domain=ZZ)


def residual(grid):
    """Square by cell convolution, remove 144 at unity, then clear V."""
    return normal(add(multiply(grid, grid), {ORIGIN: 144}, -1))


def check_controls():
    """Run the five positive controls, dropped boundary, and signed candidate."""
    seed = {ORIGIN: 12}
    assert residual(seed).is_zero
    for depth in (1, 2, 3):
        settled, boundary = sweep(seed, 2, 3, depth)
        assert residual(add(settled, boundary)).is_zero
    assert settled == {(2, 0, 0): 1, (0, 2, 0): 1, (0, 0, 2): 1}
    for p in product(range(4), repeat=3):
        if sum(p) == 3:
            assert boundary[p] == {1: 9, 2: 4, 3: 1}[max(p)]
    old, overflow = sweep({(0, 0): 12}, 2, 2, 8)
    assert old == dict.fromkeys(OLD_CELLS, 1) and not overflow
    assert residual(split_x(old)).is_zero
    print("Five full displays, each with zero residual. Old legal cells:", sorted(old))

    dropped = residual(settled)
    assert normal(settled).as_expr() == 4 - 4*U - 4*Y + 2*U**2 + 2*U*Y + 2*Y**2
    assert [dropped.coeff_monomial(p) for p in (1, U, Y, U**4, Y**4)] == [-128, -32, -32, 4, 4]
    print("Dropped boundary, full residual:", dropped.as_expr())

    candidate = {(1, 0, 0): 6, (0, 1, 0): -6, (0, 0, 1): 6}
    attack = residual(candidate)
    assert normal(candidate).as_expr() == -12 + 12*U + 12*Y
    assert attack.as_expr() == 144*U**2 + 288*U*Y + 144*Y**2 - 288*U - 288*Y
    print("Signed candidate, full residual:", attack.as_expr())


def check_box():
    """Enumerate the specified six coefficients, checking every residual cell."""
    c, u, y = np.indices((25, 25, 25), dtype=np.int64).reshape(3, -1) - 12
    roots = []
    count = positive_height = 0
    for uu, uy, yy in product(range(-3, 4), repeat=3):
        grid = {(0, 0): c, (1, 0): u, (0, 1): y,
                (2, 0): uu, (1, 1): uy, (0, 2): yy}
        square = {}
        for (i, j), a in grid.items():
            for (k, l), b in grid.items():
                cell = (i + k, j + l)
                square[cell] = square.get(cell, 0) + a*b
        square[0, 0] -= 144
        zero = np.ones(c.size, dtype=bool)
        for digit in square.values():
            zero &= digit == 0
        for i in np.flatnonzero(zero):
            roots.append((int(c[i]), int(u[i]), int(y[i]), uu, uy, yy))
        count += c.size

        if uu:
            assert square[4, 0] == uu**2
            positive_height += c.size
        else:
            height_one = (u != 0) | (uy != 0)
            for j, expected in enumerate((u*u, 2*u*uy, uy*uy)):
                assert np.all((square[2, j] == expected) | ~height_one)
            positive_height += np.count_nonzero(height_one)
    assert count == 5359375
    assert roots == [(-12, 0, 0, 0, 0, 0), (12, 0, 0, 0, 0, 0)]
    print(f"{count:,} candidates, roots {roots}")
    print(f"Top row of residual equals square of top row at all {positive_height:,} positive U-heights.")


def check_real_reading():
    """Bound the real weight of the missing boundary using the paper's capacity."""
    weight = Fraction(2, 3)
    settled = 0
    for n, front in enumerate(frontiers(12, 2, 3, 90)):
        boundary = weight**n * sum(front.values())
        assert settled + boundary == 12
        settled += weight**n * sum(amount % 2 for amount in front.values())
    lower = boundary - weight**90 * capacity(90, 2, 3)
    assert Fraction(3516275139377, 10**12) < lower <= boundary < Fraction(3516275139380, 10**12)
    print(f"Settled real sum between {float(12-boundary):.13f} and {float(12-lower):.13f} (rounded)")


def check_decimal_witness():
    """Check the first three windows of the reviewer's completed-ring example."""
    for k, e in enumerate((5, 25, 625), start=1):
        assert e % (2**k) == 1 and e % (5**k) == 0
        raw = multiply({(0, 0): e}, {(1, 0): 1 - e})
        digit = raw[1, 0]
        power = 0
        while digit % 10 == 0:
            power += 1
            digit //= 10
        certificate = {(j + 1, power - j): digit * comb(power, j)
                       for j in range(power + 1)}
        assert power + 1 > k
        reduced = Poly.from_dict(certificate, (U, V)).as_expr().subs(V, 10 - U).expand()
        assert reduced == raw[1, 0] * U
        assert not sweep(raw, 10, 2, k)[0]
        print(f"Decimal depth {k}, e={e}: {raw[1, 0]} U = {digit} (U+V)^{power} U")
        idempotents = []
        for a in range(10**k):
            if a*(a-1) % 10**k:
                continue
            for b, c in product(range(10**(k-1)), range(10**max(k-2, 0))):
                if (2*a-1)*b % 10**(k-1) or ((2*a-1)*c + b*b) % 10**max(k-2, 0):
                    continue
                idempotents.append((a, b, c))
        expected = {0, 1, e, (1-e) % 10**k}
        assert set(idempotents) == {(a, 0, 0) for a in expected}
        print(f"  All idempotents in the two-axis window, in the U chart: {sorted(expected)}")


if __name__ == "__main__":
    check_controls()
    check_box()
    check_real_reading()
    check_decimal_witness()
