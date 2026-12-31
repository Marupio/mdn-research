"""Exact binary circle experiments. A depth n fixes layers 0 through n-1."""

from math import comb, inf
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from forward_completion.windows import add, multiply, reciprocal, sites, sweep


def cut(grid, n):
    """Keep the specified window of an already settled display."""
    return {p: c for p, c in grid.items() if sum(p) < n and c}


def square(grid):
    """Convolve the entire grid with itself."""
    return multiply(grid, grid)


def error(a, b, d):
    """Return A² + B² - 1 with all terms present."""
    return add(add(square(a), square(b)), {(0,)*d: 1}, -1)


def cayley(t, d, depth):
    """Compute the principal rotation. Return A, B and the full swept error outside."""
    one = {(0,)*d: 1}
    if t.get((0,)*d, 0) % 2:
        raise ValueError("parameter must have zero origin digit")
    q, _ = reciprocal(add(one, square(t)), 2, d, depth)
    a, _ = sweep(multiply(add(one, square(t), -1), q), 2, d, depth)
    b, _ = sweep(multiply(add(t, t), q), 2, d, depth)
    inside, rest = sweep(error(a, b, d), 2, d, depth)
    if inside:
        raise ArithmeticError("rotation failed its window certificate")
    return a, b, rest


def divide_layer(layer, d):
    """Divide a homogeneous parity pattern by X₁ + ... + X_d over F₂, or return None."""
    pending = {p for p, c in layer.items() if c % 2}
    quotient = {}
    while pending:
        p = max(pending)
        if not p[0]:
            return None
        q = (p[0]-1, *p[1:])
        quotient[q] = 1
        for axis in range(d):
            neighbour = list(q)
            neighbour[axis] += 1
            pending.symmetric_difference_update([tuple(neighbour)])
    return quotient


def layer(grid, j):
    """Take layer j of a forward grid."""
    return {p: c for p, c in grid.items() if sum(p) == j and c}


def deadline(a, b, d, n):
    """First unavoidable nonzero layer of A² + B² - 1, or infinity, fixing n layers."""
    if n < 1:
        raise ValueError("positive depth required")
    a, _ = sweep(a, 2, d, n)
    b, _ = sweep(b, 2, d, n)
    digits, _ = sweep(error(a, b, d), 2, d, n+1)
    if digits:
        return min(map(sum, digits))
    for k in range(1, n):
        if divide_layer(layer(add(a, b), k), d) is None:
            return 2*k
    return inf


def complete(b, d, n, negative=False):
    """Choose the unique A in the indicated branch for a permitted binary B window."""
    if n < 1 or any(c != 1 or sum(p) >= n or min(p) < 0 or len(p) != d
                    for p, c in b.items()):
        raise ValueError("expected settled binary support in the window")
    if any(sum(p) < 2 for p in b) or any(
            divide_layer(layer(b, j), d) is None for j in range(2, n)):
        raise ValueError("impossible B in the real-axis branches")
    a, _ = sweep({(0,)*d: -1 if negative else 1}, 2, d, min(n, 2))
    for j in range(2, n):
        digits, _ = sweep(error(a, b, d), 2, d, j+2)
        correction = divide_layer(layer(digits, j+1), d)
        if correction is None:
            raise ArithmeticError("no next layer")
        a.update(correction)
    inside, tail = sweep(error(a, b, d), 2, d, n+1)
    if inside:
        raise ArithmeticError("residual under cutoff")
    return a, tail


def counts(d, n):
    """Count passing, one-layer-longer and indefinitely extendible binary pairs."""
    if d < 1 or n < 1:
        raise ValueError("positive dimension and depth required")
    if n == 1:
        return 2, 2, 2
    sizes = [comb(j+d-1, d-1) for j in range(n)]
    live = 4 << sum(sizes[1:-1])
    extra = live << (sizes[-1] - sizes[n//2])
    previous = live >> sizes[(n-1)//2]  # E(n-1), after cancelling the last free layer
    passed = previous << (2*sizes[-1])
    return passed, extra, live


def extremal(k):
    """The product X(X-2)...(X-2(k-1)), using the signed grid X-j(X+Y)."""
    t = {(0, 0): 1}
    for j in range(k):
        t = multiply(t, {(1, 0): 1-j, (0, 1): -j})
    return {p: c for p, c in t.items() if c}


def shadow(grid, index):
    """Read a finite two-axis grid in a signed one-direction binary channel."""
    return sum(c * (2*index)**x * (2*(1-index))**y for (x, y), c in grid.items())


def example():
    """Print the two prefixes, census and the first digits of the hidden turn."""
    a = {(0, 0): 1}
    for b in ({(2, 0): 1}, {(2, 0): 1, (1, 1): 1}):
        print("B", b, "full error", error(a, b, 2), "first unavoidable layer",
              deadline(a, b, 2, 3))
    print("depth  pass  extra  forever")
    for n in range(1, 8):
        print(n, *counts(2, n))
    a, b, tail = cayley({(1, 1): 1}, 2, 10)
    print("z(XY) with X exponent decreasing from left to right")
    for j in range(10):
        print(j, *(''.join(str(g.get(p, 0)) for p in reversed(list(sites(2, j))))
                   for g in (a, b)))
    print("full swept error", sorted(tail.items()))


if __name__ == "__main__":
    example()
