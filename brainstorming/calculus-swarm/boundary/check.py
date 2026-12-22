"""Small carry sweeps for the three-face problem. No scalar axis readings."""
from itertools import product
from sympy import Poly, symbols, expand, diff
X,Y,Z = symbols("X Y Z")
axes = X,Y,Z


def sweep(f, steps, depth):
    """Keep visible binary digits, separating the unobserved outgoing carries."""
    cells = Poly(f, *steps).as_dict()
    visible = set()
    for p in sorted(product(range(depth), repeat=len(steps)), key=sum):
        if sum(p) >= depth:
            break
        carry, digit = divmod(cells.get(p, 0), 2)
        if digit:
            visible.add(p)
        for i in range(len(p)):
            q = list(p)
            q[i] += 1
            q = tuple(q)
            cells[q] = cells.get(q, 0) + carry
    return visible


def lap(f):
    """Use all three shifts directly for the tangential Laplacian."""
    return expand(sum(diff(f, a, a) - diff(f, a, b)
                      for a, b in zip(axes, (Y, Z, X))))


def test():
    f = X**2 * Y**2 * Z
    assert sweep(f, axes, 6) == {(2,2,1)}
    assert not sweep(lap(f), axes, 4)
    assert sweep(lap(f), axes, 5)
    # Powers of X - wY in the basis 1,w with w² = -1-w.
    a, b = 1, 0
    parts = {}
    for j in range(1, 13):
        a, b = expand(X*a + Y*b), expand(-Y*a + (X+Y)*b)
        parts[j] = b
    g = parts[12] + 24*parts[9] + 192*parts[6] + 512*parts[3]
    assert lap(g) == 0
    digits = sweep(g, axes, 13)
    assert digits and {sum(p) for p in digits} == {12}
    assert all(min(p) > 0 for p in digits)
    for axis in axes:
        steps = tuple(a for a in axes if a != axis)
        face = Poly(g, *axes).as_dict()
        trace = sum(c*X**i*Y**j*Z**k for (i,j,k), c in face.items()
                    if (i,j,k)[axes.index(axis)] == 0)
        assert not sweep(trace, steps, 13)
        print(axis, "first new face digits at depth 14", sorted(sweep(trace, steps, 14)))
    print("Layer 12 interior", sorted(digits))


if __name__ == "__main__":
    test()
