"""Read matched synthesis depths from the first digit layer of three tenths."""

from collections import Counter
from functools import lru_cache
from math import comb
from check import digit, moment, triple


def stencil(get_digit, point):
    """Sum ten cells on total-degree layer −3 below a point on layer zero."""
    x, y, z = point
    return sum(comb(3, i) * comb(3-i, j) * get_digit((x-i, y-j, z-3+i+j))
               for i in range(4) for j in range(4-i))


def difference(get_digit, a, b):
    """Pair two samples. The input must have more than a+b terms on each axis."""
    return (stencil(get_digit, (-a, -b, a+b))
            - stencil(get_digit, (a, b, -a-b))) % 10


def read_digit(get_digit, prime, place):
    """Read digit j in base p given n>2·2^j for p=2 or n>3·5^j for p=5."""
    assert prime in (2, 5) and place >= 0
    h = prime**place
    square = difference(get_digit, h, h) % prime
    if prime == 2 or square == 0:
        return square
    mixed = difference(get_digit, h, 2*h) % prime
    return (1 + 2 * mixed * pow(square, -1, prime)) % prime


def read_decimal(get_digit, places):
    """Combine the first k bits and first k quinary digits, given n>3·5^(k−1)."""
    binary = sum(2**j * read_digit(get_digit, 2, j) for j in range(places))
    quinary = sum(5**j * read_digit(get_digit, 5, j) for j in range(places))
    return (quinary + 5**places * ((binary-quinary)*pow(5**places, -1, 2**places)
                                    % (2**places)))


def direct_display(n):
    """Materialize the existing finite triple product in the signed convention."""
    raw = triple(n, n, n)
    grid = Counter({cell: (v+4) % 10 - 4 for cell, v in raw.items()})
    return grid.__getitem__


@lru_cache(None)
def offset_moment(n, cell):
    """Evaluate a single raw coefficient through shifted letter multiplicities."""
    factors = []
    for x in cell:
        v = x + 1
        factor = [0] * max(n+v, 0)
        for k in range(max(0, -v), n):
            factor[k+v] = (-1)**k * comb(n, k+1)
        if not factor:
            return 0
        factors.append(factor)
    return moment(factors)


class Sample:
    """A sparse observation interface, separate from the decoder."""

    def __init__(self, n):
        self.terms = n
        self.cells = set()

    def __call__(self, cell):
        """Read one observed digit using the moment formula."""
        assert sum(cell) == -3
        self.cells.add(cell)
        return offset_moment(self.terms, tuple(sorted(cell))) % 10


def checks():
    """Compare the actual digit grids, shifted moments, and depth readings."""
    cases = 0
    for n in (4, 5, 7, 8, 12, 16, 19, 23, 27, 31):
        grid = direct_display(n)
        sample = Sample(n)
        assert grid((-1, -1, -1)) % 10 == digit(3, n)
        for a, b in [(1, 1), (1, 2), (2, 2), (2, 3), (5, 5), (5, 10)]:
            if a+b >= n:
                continue
            actual = difference(grid, a, b)
            assert actual == comb(n, a)*comb(n, b) % 10
            assert actual == difference(sample, a, b)
            cases += 1
        for cell in sample.cells:
            assert sample(cell) == grid(cell) % 10
        places = 2 if n > 15 else 1
        assert read_decimal(grid, places) == n % 10**places
    print(cases, 'paired stencils passed, on ten finite triple grids.')
    for n in (7, 12, 27, 83, 127):
        grid = Sample(n)
        places = 3 if n > 75 else 2 if n > 15 else 1
        result = read_decimal(grid, places)
        assert result == n % 10**places
        print(f'n={n}, centre={digit(3,n)}, read {places} decimal place(s):',
              f'{result:0{places}d}, from {len(grid.cells)} cells')
    grid = Sample(3)
    print('Boundary control: n=3, a=1, b=2, observed', difference(grid, 1, 2),
          'versus', comb(3, 1)*comb(3, 2) % 10, 'if the strict cutoff were ignored.')


if __name__ == '__main__':
    checks()
