"""Run from any directory with Python 3. No external packages required."""
from math import comb, gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.forward_completion.windows import add, sweep


def derivative(grid):
    """Differentiate each position before carrying in either direction."""
    out = {}
    for (a, b), c in grid.items():
        if a:
            out[a-1, b] = out.get((a-1, b), 0) + a*c
        if b:
            out[a, b-1] = out.get((a, b-1), 0) - b*c
    return {p: c for p, c in out.items() if c}


def costs(a, b):
    """Return minimum finite multiplier and first failed depth for one copy."""
    n = a + b + 1
    scale, first = 1, None
    for k in range(b + 1):
        c = (1 << k) * comb(b, k)
        m = n - k
        scale = lcm(scale, m // gcd(m, c))
        if (c & -c) < (m & -m):
            depth = m - 1 + (c & -c).bit_length()
            first = min(depth, first) if first else depth
    return scale, first


def visible(grid, depth):
    """Encode the actual triangular sweep as a bit mask for set membership."""
    digits, boundary = sweep(grid, 2, 2, depth)
    assert all(i + j >= depth for i, j in boundary)
    return sum(1 << ((i+j)*(i+j+1)//2+i) for i, j in digits)


def derivatives_at(depth):
    """Enumerate the image using binary input cells, with no axis elimination."""
    image = {0: {}}
    for degree in range(1, depth+1):
        for i in range(degree+1):
            d = derivative({(i, degree-i): 1})
            extra = {}
            for grid in image.values():
                candidate = add(grid, d)
                extra[visible(candidate, depth)] = candidate
            image.update(extra)
    return image


def check():
    """Cross-check the formulas by full small images and finite witnesses."""
    for depth in range(1, 6):
        image = derivatives_at(depth)
        print('depth', depth, 'distinct visible derivatives', len(image))
        for degree in range(depth):
            for i in range(degree+1):
                first = costs(i, degree-i)[1]
                target = visible({(i, degree-i): 1}, depth)
                assert (target in image) == (first is None or first > depth)

    for n in range(1, 65):
        for a in range(n):
            b = n-1-a
            scale, first = costs(a, b)
            assert costs(b, a) == (scale, first)
            top = n*comb(n-1, a)
            assert scale // (scale & -scale) == top // (top & -top)
            assert (first is None) == (scale % 2 == 1)
            p = {(j, n-j): comb(n, j) for j in range(a+1, n+1)}
            assert derivative(p) == {(a, b): top}
    print('2080 cells checked for symmetry, odd factor and telescoping')

    for t in range(2, 11):
        b = 1 << (t-2)
        assert costs(3*b, b)[1] == 4*b + t-1
        scale = costs(3*b, b)[0]
        assert scale % 4 == 2
    assert costs(6, 2) == (126, 10)
    error = add(derivative({(7, 2): 1}), {(6, 2): -1})
    assert sweep(error, 2, 2, 9) == ({}, {(6, 3): 3, (7, 2): 2, (8, 1): -1})
    print('X^6 Y^2 residual at depth 9 and 10', sweep(error, 2, 2, 9),
          sweep(error, 2, 2, 10))


if __name__ == '__main__':
    check()
