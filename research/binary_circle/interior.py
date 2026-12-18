"""Interior steps on the binary forward circle. Integer lists are low power first."""

from math import comb


def label(i, j):
    """Name the cell with i X steps and j Y steps for the time experiment."""
    return ''.join(name+('^'+str(p) if p > 1 else '')
                   for name, p in zip('XY', (i, j)) if p) or '1'


def moments(i, j):
    """All coefficients of (1+J)^i (1-J)^j as exact signed integers."""
    return tuple(sum((-1)**b*comb(j, b)*comb(i, r-b)
                     for b in range(max(0, r-i), min(j, r)+1)) for r in range(i+j+1))


def readings(i, j):
    """Linear and quadratic coefficients, with zeroes included at shallow cells."""
    s = i-j
    return s, (s*s-i-j)//2


def locate(linear, quadratic):
    """Recover the unique single cell or reject an impossible pair of readings."""
    layer = linear*linear-2*quadratic
    if layer < abs(linear):
        raise ValueError('No forward cell has those readings')
    return (layer+linear)//2, (layer-linear)//2


def in_diagonal(coefficients):
    """Rewrite a signed polynomial in J² as one in L=XY by J²=1-L."""
    return tuple((-1)**b*sum(comb(a, b)*coefficients[a] for a in range(b, len(coefficients)))
                 for b in range(len(coefficients)))


def split(i, j):
    """Return E(L), O(L) for a one-cell step minus one ordinary tick, E+J O."""
    parts = list(moments(i, j))
    parts[0] -= 1
    return in_diagonal(parts[::2]), in_diagonal(parts[1::2])


def order(coefficients):
    """First nonzero layer of a polynomial in L. None denotes exact zero."""
    return min((2*j+(v & -v).bit_length()-1 for j, v in enumerate(coefficients) if v),
               default=None)


def first_split(even, odd, rate_order=1):
    """First layer distinguishing mirror distances to the same ordinary clock."""
    r, s = order(even), order(odd)
    if r is None or s is None:
        return None
    return 2*rate_order+4+r+s


def encode(grid):
    """Pack a settled binary prefix."""
    return sum(1 << ((x+y)*(x+y+1)//2+y) for x, y in grid)
