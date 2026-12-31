"""Small exact experiments for the matched directional fractions notebook."""

from collections import Counter
from itertools import product
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.carry_geometry.triple_fractions import triple


def neighbours(point, axis):
    """Move one step from the designated axis to any other axis."""
    for destination in range(len(point)):
        if destination != axis:
            cell = list(point)
            cell[axis] -= 1
            cell[destination] += 1
            yield tuple(cell)


def walk_centre(dim, n):
    """Form each finite geometric factor by repeatedly shifting the last layer."""
    zero = (0,) * dim
    grid = Counter({zero: 1})
    for axis in range(dim):
        previous = grid
        grid = Counter(previous)
        for _ in range(n - 1):
            following = Counter()
            for cell, amount in previous.items():
                for child in neighbours(cell, axis):
                    following[child] -= amount
            grid.update(following)
            previous = following
    return grid[zero]


def moment(factors):
    """Integrate a product in the basis x^k/k! with exponential weight."""
    poly = [1]
    for factor in factors:
        new = [0] * (len(poly) + len(factor) - 1)
        for i, left in enumerate(poly):
            for j, right in enumerate(factor):
                new[i + j] += left * right * comb(i + j, i)
        poly = new
    return sum(poly)


def laguerre(n):
    """Coefficients of L_n in the divided power basis."""
    return [(-1)**k * comb(n, k) for k in range(n + 1)]


def prefix(n):
    """Sum L_0 through L_(n−1) in the same basis."""
    return [(-1)**k * comb(n, k + 1) for k in range(n)]


def franel(n):
    """Signed Franel number from the word count."""
    return (-1)**n * sum(comb(n, j)**3 for j in range(n + 1))


def closed_centre(n):
    """Exact three-axis centre from two adjacent signed Franel numbers."""
    a = (3*n + 1) * franel(n) + (24*n - 16) * franel(n - 1)
    value, rem = divmod(n*n * (12 - a), 12)
    assert rem == 0
    return value


def weight(m, row):
    """Multiply one-digit weights from the least significant end."""
    value = 1
    while m:
        m, digit = divmod(m, len(row))
        value = value * row[digit] % len(row)
    return value


def mod_five(d, n):
    """Centre residue by rotating axes and reading base-five digits."""
    blocks, j = divmod(d, 5)
    m, r = divmod(n, 5)
    if j < 2:
        base = 1
    elif j == 2:
        base = n
    elif j == 3:
        base = r*r + (0, 0, 3, 0, 1)[r] * weight(m, [1, 3, 0, 4, 1])
    else:
        base = r**3 + (3 if r == 4 else 0) * weight(m, [1, 4, 2, 3, 1])
    return pow(n, blocks, 5) * base % 5


def digit(d, n):
    """Centre digit in the residue convention 0 through 9."""
    residue = mod_five(d, n)
    return residue + 5*((n - residue) % 2)


def tests():
    """Cross-check finite grids, combinatorial moments, and digit rules."""
    count = 0
    for d, stop in [(2, 8), (3, 12), (4, 6), (5, 4)]:
        raw = []
        for n in range(1, stop + 1):
            c = walk_centre(d, n)
            assert c == moment([prefix(n)] * d)
            assert c % 10 == digit(d, n)
            if d == 3:
                assert c == triple(n, n, n)[-1, -1, -1]
            raw.append(c)
            count += 1
        print(f'{d} axes, direct finite grid:', raw)
    print(count, 'direct centre calculations passed, including 12 existing triple() calls.')
    for d in [3, 4]:
        print(f'F_{d} exact:', [moment([laguerre(r)] * d) for r in range(5)])
    for n in range(1, 81):
        assert moment([prefix(n)] * 3) == closed_centre(n)
    print('Two-Franel formula exact for n=1..80.')
    for d, n in product(range(2, 27), range(1, 17)):
        assert moment([prefix(n)] * d) % 10 == digit(d, n)
    print('Moment vs decimal digit for d=2..26 and n=1..16 passed.')
    checks = 0
    for d, p in product(range(2, 7), [2, 3, 5, 7, 11]):
        row = [moment([laguerre(t)] * d) % p for t in range(p)]
        for n in range(1, 32):
            m, r = divmod(n, p)
            base = r**(d-1)
            predicted = base + (moment([prefix(r)]*d) - base) * weight(m, row)
            assert (moment([prefix(n)]*d) - predicted) % p == 0
            checks += 1
    print(checks, 'prime formula checks passed.')
    for d in [3, 4]:
        nmax = 5**7
        hist = Counter(digit(d, n) for n in range(1, nmax + 1))
        print(f'{d} axes, n=1..{nmax}:', [hist[k] for k in range(10)])
        if d == 3:
            count = sum(digit(d, n) != n*n % 10 for n in range(1, nmax + 1))
            assert count == 2*4**6
            print('Deviations from the square:', count)
        else:
            assert hist[4] == hist[9] == 0


if __name__ == '__main__':
    tests()
