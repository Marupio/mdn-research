"""Exact checks on signed finite stencils. Differentiate before using the carry."""
from sympy import Matrix, Poly, symbols, sympify

X, Y, Z = symbols("X Y Z")
A = X*Y + Y*Z + Z*X
B = X*Y*Z


def source(field):
    """Accumulate -L on raw positions by deleting two ordered steps."""
    out = {}
    for p, count in Poly(field, X, Y, Z).terms():
        for a in range(3):
            for b, sign in ((a, -1), ((a+1) % 3, 1)):
                q = list(p)
                copies = sign * count * q[a]
                q[a] -= 1
                copies *= q[b]
                q[b] -= 1
                if copies:
                    key = tuple(q)
                    out[key] = out.get(key, 0) + copies
    return sum(c*X**i*Y**j*Z**k for (i, j, k), c in out.items())


def reduced(grid):
    """Use the formal rewrite Z = 2-X-Y, retaining every term."""
    return Poly(sympify(grid).subs(Z, 2-X-Y), X, Y).as_dict()


def blank_field(q):
    """Return the unique integer field hiding q, or None if impossible."""
    target = reduced(q)
    if not target:
        return 0
    d = max(map(sum, target))
    fields = [B*X**i*Y**(n-i) for n in range(d+1) for i in range(n+1)]
    columns = [reduced(source(f)) for f in fields] + [target]
    rows = [[c.get((i, n-i), 0) for c in columns]
            for n in range(d+2) for i in range(n+1)]
    matrix, pivots = Matrix(rows).rref()
    if len(fields) in pivots:
        return None
    assert len(pivots) == len(fields)
    weights = matrix[:len(fields), -1]
    if all(w.is_integer for w in weights):
        return sum(w*f for w, f in zip(weights, fields))
    return None


def rank(columns):
    """Rank over the rationals of exact integer columns."""
    cells = sorted(set().union(*columns))
    return Matrix([[col.get(p, 0) for col in columns] for p in cells]).rank()


def check():
    assert blank_field(0) == 0
    assert blank_field(1) is None
    assert blank_field(2) == B
    assert blank_field(12*A) is None
    assert blank_field(B) is None
    assert reduced(blank_field(12*B)) == reduced(A*B)
    irregular = B*(X**2-3*Y+7)
    assert reduced(blank_field(source(irregular))) == reduced(irregular)
    assert reduced(source(B)) == {(0, 0): 2}
    assert reduced(source(B*A)) == reduced(12*B)
    assert reduced(source(A**2 + 4*B)) == reduced(12*A)
    affine = [reduced(source(f)) for f in (B, B*X, B*Y)]
    assert rank(affine) == 3
    assert rank(affine + [reduced(X), reduced(Y)]) == 5
    basis = []
    hidden = []
    obstruction = []
    for d in range(15):
        for j in range(d//3 + 1):
            if (d-3*j) % 2 == 0:
                g = A**((d-3*j)//2)*B**j
                basis.append(reduced(g))
                hidden.append(reduced(source(B*g)))
        if d % 6 == 2:
            obstruction.append(reduced(A**(d//2)))
        assert rank(hidden) == len(hidden)
        total = len(hidden) + (d+4)//6
        assert rank(hidden + basis) == rank(hidden + obstruction) == total
        print(f"degree {d:2}: {len(obstruction)} independent symmetric readings")


if __name__ == "__main__":
    check()
