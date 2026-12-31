"""Check spare-axis recovery on the full raw three-dimensional cascades."""
from collections import defaultdict
from math import comb
from pathlib import Path
from random import Random
import sys
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "research/forward_completion"))
from windows import multiply

X, Y, Z = sp.symbols("X Y Z")


def raw(digits, n, pivot):
    """Use a Pascal recurrence to grow each transverse layer."""
    grid = {}
    for k, digit in enumerate(digits, 1):
        weights = [digit]
        for j in range(n):
            for r, d in enumerate(weights):
                position = [r, j-r]
                position.insert(pivot, -k-j)
                if d:
                    grid[tuple(position)] = d
            weights = [-(u+v)*(k+j)//(j+1)
                       for u, v in zip([0]+weights, weights+[0])]
    return grid


def read_face(grid, pivot, n, m, slots):
    """Interpret the least face with its two-direction carry and solve by degree."""
    lo = min(p[pivot] for p in grid)
    L = 1-n-lo
    t = sp.Symbol("t")
    # t is the formal inverse of the remaining input axis. Z = 10 - 1/t.
    # Expand powers by integer coefficients, retaining all terms.
    coeff = defaultdict(int)
    for pos, d in grid.items():
        if pos[pivot] == lo:
            u, z = pos[1-pivot], pos[2]
            for j in range(z+1):
                coeff[-u-j] += d * comb(z, j)*10**(z-j)*(-1)**j
    factor = comb(n+L-2, n-1)*(-10)**(n-1)
    rem = sp.Poly(sum(d*t**i for i, d in coeff.items() if d)/factor, t)
    digits = []
    for k in range(slots, 0, -1):
        template = sp.Poly(t**k * sum(comb(k+j-1, j)*(1-10*t)**j for j in range(m)), t)
        d = rem.nth(k+m-1)/template.LC()
        digits.append(d)
        rem -= template.mul_ground(d)
    assert rem.is_zero
    return tuple(reversed(digits))


def symbolic(grid):
    """Convert a full Laurent display into a formal expression."""
    return sum(v*X**x*Y**y*Z**z for (x, y, z), v in grid.items())


if __name__ == "__main__":
    rng = Random(161216)
    for _ in range(36):
        a, b = [[rng.randint(-9, 9) for _ in range(rng.randrange(5))]
                + [rng.randint(1, 9)] for _ in range(2)]
        n, m = rng.randint(1, 6), rng.randint(1, 6)
        g = multiply(raw(a, n, 0), raw(b, m, 1))
        assert read_face(g, 0, n, m, len(b)) == tuple(a[-1]*x for x in b)
        assert read_face(g, 1, m, n, len(a)) == tuple(b[-1]*x for x in a)
    print("Both face decoders passed on 36 signed products")
    first = multiply(raw([1, 1], 1, 0), raw([1, 2], 1, 1))
    second = multiply(raw([-1, 12], 1, 0), raw([-1, 11], 1, 1))
    difference = sp.expand(X**2*Y**2*(symbolic(first)-symbolic(second)))
    assert sp.expand(difference.subs(Y, 10-X-Z)) == -13*Z
    print("Cleared difference under three-direction carrying is -13Z")
