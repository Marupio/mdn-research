"""Binary forward windows, written from scratch.

An element at depth n is a dict {(i, j): 0 or 1} over cells with i + j < n.
Two units at a cell carry one unit to each forward neighbour.  Whatever would
land on layer n or beyond is outside the window and is dropped here; these
scripts only compare windows.
"""
from itertools import product


def cells(n):
    return [(i, k - i) for k in range(n) for i in range(k, -1, -1)]  # X end first


def norm(raw, n):
    g = dict(raw)
    out = {}
    for k in range(n):
        for i in range(k, -1, -1):
            c = g.get((i, k - i), 0)
            d = c & 1
            q = (c - d) // 2
            if d:
                out[(i, k - i)] = 1
            if q and k + 1 < n:
                g[(i + 1, k - i)] = g.get((i + 1, k - i), 0) + q
                g[(i, k - i + 1)] = g.get((i, k - i + 1), 0) + q
    return out


def add(a, b, n, sb=1):
    raw = dict(a)
    for c, v in b.items():
        raw[c] = raw.get(c, 0) + sb * v
    return norm(raw, n)


def sub(a, b, n):
    return add(a, b, n, -1)


def mul(a, b, n):
    raw = {}
    for (i, j), v in a.items():
        for (k, l), w in b.items():
            if i + j + k + l < n:
                raw[(i + k, j + l)] = raw.get((i + k, j + l), 0) + v * w
    return norm(raw, n)


def const(c, n):
    return norm({(0, 0): c}, n)


def inv(u, n):
    """Inverse of a grid whose unity digit is 1, by x <- x (2 - u x)."""
    assert u.get((0, 0)) == 1
    x = {(0, 0): 1}
    for _ in range(n.bit_length() + 1):
        x = mul(x, sub(const(2, n), mul(u, x, n), n), n)
    assert mul(u, x, n) == {(0, 0): 1}
    return x


def key(a, n):
    return ''.join('/' * (c[0] + c[1] > 0 and c[1] == 0) + str(a.get(c, 0)) for c in cells(n))


def show(a, n):
    return ' '.join(''.join(str(a.get((i, k - i), 0)) for i in range(k, -1, -1)) for k in range(n))


def everything(n, unity=None):
    cs = cells(n)
    for bits in product((0, 1), repeat=len(cs)):
        if unity is not None and bits[0] != unity:
            continue
        yield {c: 1 for c, b in zip(cs, bits) if b}


def point(t, n):
    """School recipe: A = (1 - t^2)/(1 + t^2), B = 2t/(1 + t^2)."""
    one = const(1, n)
    t2 = mul(t, t, n)
    d = inv(add(one, t2, n), n)
    return mul(sub(one, t2, n), d, n), mul(add(t, t, n), d, n)


def turn(p, q, n):
    (a, b), (c, d) = p, q
    return sub(mul(a, c, n), mul(b, d, n), n), add(mul(a, d, n), mul(b, c, n), n)
