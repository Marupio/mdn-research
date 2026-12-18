"""Independent arithmetic in the chart Y = 2-X for testing the direct grid code.

A tuple stores the coefficients of X^i modulo 2^(N-i) for 0 <= i < N.
All comparisons are in that finite quotient. The only common inputs to the
circle computation are the prescribed button rates, verified back against
the known point coordinates.
"""

from functools import lru_cache
from math import comb
from os import environ

from rows import angle_for_pair, row_turn
from velocity import combine


N = int(environ.get("MDN_AUDIT_LAYERS", 16))
if N not in (16, 24):
    raise ValueError("The stored test cutoffs are 16 and 24")
MOD = 2**N
MASKS = tuple(2**(N-i)-1 for i in range(N))
ZERO = (0,)*N
ONE = (1,)+ZERO[:-1]
AXIS_X = (0, 1)+ZERO[:-2]
AXIS_Y = (2, MASKS[1])+ZERO[:-2]


def add(p, q, c=1):
    return tuple((a+c*b) & m for a, b, m in zip(p, q, MASKS))


def scaled(p, c):
    return tuple((c*a) & m for a, m in zip(p, MASKS))


def normalized(p):
    return tuple(a & m for a, m in zip(p, MASKS))


def times(p, q):
    buf = [0]*N
    for j, a in enumerate(p):
        if a:
            for i in range(N-j):
                buf[i+j] += a*q[i]
    return normalized(buf)


def norm2(p, q):
    return add(times(p, p), times(q, q))


def reciprocal(p):
    """Double the precision of a unit inverse by Newton iteration."""
    assert p[0] & 1
    u = ONE
    k = 1
    while k < N:
        u = times(u, add(scaled(ONE, 2), times(u, p), -1))
        k *= 2
    assert times(p, u) == ONE
    return u


def from_grid(a):
    """Eliminate Y in each signed monomial and reduce the coefficients."""
    buf = [0]*N
    for (i, j), c in a.items():
        for k in range(min(N-i, j+1)):
            buf[k+i] += c*comb(j, k)*(-1)**k*2**(j-k)
    return normalized(buf)


def first(p):
    """First occupied layer, or N if the visible grid vanishes."""
    return min((i+(a & -a).bit_length()-1 for i, a in enumerate(p) if a), default=N)


def griddigits(p):
    """Expand the leading 2 powers via X+Y, then remove all recovered cells."""
    out = {}
    while any(p):
        d = first(p)
        changes = {}
        for i in range(d+1):
            if (p[i] >> (d-i)) & 1:
                for k in range(d-i+1):
                    if comb(d-i, k) & 1:
                        cell = (i+k, d-i-k)
                        changes[cell] = 1-changes.get(cell, 0)
        out.update({pos: 1 for pos, val in changes.items() if val})
        p = add(p, from_grid(changes), -1)
        assert first(p) > d
    return out


def stripe(p):
    """Return the first changed layer and its X-first mask."""
    d = first(p)
    assert d < N
    bits = griddigits(p)
    return d, ''.join(str(bits.get((d-i, i), 0)) for i in range(d+1))


def product(p, q):
    a, b = p
    c, d = q
    return add(times(a, c), times(b, d), -1), add(times(a, d), times(b, c))


def inverse(p):
    return p[0], scaled(p[1], -1)


def tan_from_half(h):
    """Invert arctan by successive correction. Its nonlinear terms gain at least two layers."""
    z = h
    assert first(h)
    for _ in range(N//2+1):
        sq = times(z, z)
        zpow = z
        s = h
        for j in range(3, N, 2):
            zpow = times(zpow, sq)
            s = add(s, zpow, (-1)**((j+1)//2)*pow(j, -1, MOD))
        if s == z:
            return z
        z = s
    raise ArithmeticError('Arctangent inverse did not settle')


def point(h):
    """Construct both circular coordinates by the rational half-angle formulas."""
    z = tan_from_half(h)
    s = times(z, z)
    r = reciprocal(add(ONE, s))
    p = (times(add(ONE, s, -1), r), scaled(times(z, r), 2))
    assert norm2(*p) == ONE
    return p


@lru_cache
def speed(mixed=False):
    """Verify the two matched rates and their common first layer."""
    turns = [row_turn(j, N+1) for j in (0, -1, 1, 2)]
    q = combine(turns, [1, -2, 3, -1] if mixed else [1, 0, 0, 0], N+1)
    v = from_grid(angle_for_pair(q, N))
    assert point(v) == tuple(map(from_grid, q))
    assert first(v) == 1 and cut(v, 2) == cut(AXIS_X, 2)
    return v


def cells(depth):
    return [(d-j, j) for d in range(depth) for j in range(d+1)]


def cell_turns(depth, mixed=False):
    """Compute single-cell turns independently of the J expansion."""
    h = speed(mixed)
    return [point(times(h, from_grid({cell: 1}))) for cell in cells(depth)]


def distance(left, right):
    return norm2(add(left[0], right[0], -1), add(left[1], right[1], -1))


def cut(poly, depth):
    return tuple(a & (2**(depth-i)-1) for i, a in enumerate(poly[:depth]))
