"""Compare signed-grid carries against polynomial gcd and parity tests."""

from collections import Counter
from itertools import product
from sympy import Poly, symbols

X, Y = symbols("X Y")


def first_layer(grids):
    """Sweep all grids together, retaining every carry until any bit survives."""
    work = [Counter(g) for g in grids]
    depth = 0
    while any(work):
        rows = []
        for grid in work:
            row = []
            for i in range(depth + 1):
                j = depth - i
                q, bit = divmod(grid.pop((i, j), 0), 2)
                if q:
                    grid[i+1, j] += q
                    grid[i, j+1] += q
                row.append(bit)
            rows.append(row)
        if any(map(any, rows)):
            return depth, rows
        depth += 1
    return None, []


def verify(m, n):
    expressions = (m, n, m*m-n*n, 2*m*n, m*m+n*n)
    grids = [Poly(e, X, Y).as_dict() for e in expressions]
    u, v, a, b, c = [Poly(e.subs(Y, 2-X), X) for e in expressions]
    assert a*a+b*b == c*c
    r, inputs = first_layer(grids[:2])
    s, outputs = first_layer(grids[2:])
    if r is None:
        assert s is None and u.is_zero and v.is_zero
        return 'zero'
    equal = inputs[0] == inputs[1]
    assert s == 2*r + equal, (m, n, r, s)
    assert any(outputs[1]) == equal
    primitive = a.gcd(b).gcd(c).is_one
    assert primitive == (u.gcd(v).is_one and not (u-v).set_modulus(2).is_zero)
    return ('primitive' if primitive else 'common factor', 'equal' if equal else 'different')


def main():
    inputs = [i+j*X+k*Y for i, j, k in product(range(-1, 2), repeat=3)]
    print(Counter(verify(m, n) for m, n in product(inputs, repeat=2)))
    for r in range(9):
        assert verify(X**r, Y**(r+1)) == ('primitive', 'different')
        assert verify(X**r, X**r+Y**(r+1)) == ('primitive', 'equal')
    print("Primitive triples first visible at each depth 0 through 17.")


if __name__ == '__main__':
    main()
