"""Exact restriction ranks over F₂. A set represents the support of a polynomial."""

from itertools import product
from math import comb

from circle import sites


def times(f, g):
    """Multiply sparse polynomials modulo two."""
    h = set()
    for p in f:
        for q in g:
            h.symmetric_difference_update([tuple(i+j for i, j in zip(p, q))])
    return h


def restrict(p, images, q):
    """Substitute q-variable polynomials into one monomial."""
    f = {(0,)*q}
    for a, image in zip(p, images):
        for _ in range(a):
            f = times(f, image)
    return f


def rank(rows):
    """Compute binary rank by pivot elimination with bit vectors."""
    pivots = {}
    for v in rows:
        while v:
            j = v.bit_length()
            if j not in pivots:
                pivots[j] = v
                break
            v ^= pivots[j]
    return len(pivots)


def linear_test(d, r):
    """Use every binary map, with the dependent last step already eliminated."""
    D, q = d-1, r-1
    outputs = list(sites(q, 1))
    forms = [{p for i, p in enumerate(outputs) if code >> i & 1} for code in range(2**q)]
    for k in range(1, 2**r):
        inputs = list(sites(D, k))
        rows = []
        for images in product(forms, repeat=D):
            matrix = dict.fromkeys(sites(q, k), 0)
            for i, p in enumerate(inputs):
                for monomial in restrict(p, images, q):
                    matrix[monomial] |= 1 << i
            rows.extend(matrix.values())
        nullity = len(inputs)-rank(rows)
        assert nullity == (comb(D, r) if k == 2**r-1 else 0)
        print(f"{d} -> {r}, degree {k}, {len(inputs)} coefficients, kernel dimension {nullity}")


def nonlinear_test():
    """Check separation of all leading monomials from each other and the later tail."""
    tested = 0
    for D in range(2, 6):
        for k in range(1, 9):
            weights = [(k+1)**i for i in range(D)]
            offset = 1+k*max(weights)
            powers = [w+offset for w in weights]
            values = {sum(p*v for p, v in zip(pos, powers)) for pos in sites(D, k)}
            assert len(values) == comb(k+D-1, k)
            assert max(values) < (k+1)*min(powers)
            tested += len(values)
    assert restrict((1, 1, 1), [{(1,)}, {(2,)}, {(1,), (2,)}], 1) == {(4,), (5,)}
    print("XYZ check and", tested, "distinct leading monomials across nonlinear tests passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    linear_test(3, 2)
    linear_test(4, 2)
    linear_test(4, 3)
    nonlinear_test()
