"""Mirror turns: grids whose mirror image is their reciprocal.

Swap the two steps of a grid to get its mirror image. The mirror product of
a grid is the grid times its mirror image. Part one treats finite grids in
any radix, backward cells allowed, as exact numbers modulo carries. Part two
works in binary forward windows with the two-neighbour carry.

The Gaussian instrument reads X as h + h*i and Y as h - h*i for radix 2h.
The edge instruments read one boundary row as an ordinary number. All three
are outside readings. The arithmetic itself gives no step a value.
"""

from fractions import Fraction
from itertools import product
from math import factorial
import random


# ------------------------------------------------- finite grids, any radix

def times(left, right):
    """Convolve two finite grids given as {(x, y): digit}."""
    out = {}
    for (x1, y1), v1 in left.items():
        for (x2, y2), v2 in right.items():
            key = (x1 + x2, y1 + y2)
            out[key] = out.get(key, 0) + v1 * v2
    return {k: v for k, v in out.items() if v}


def mirror(grid):
    return {(y, x): v for (x, y), v in grid.items()}


def mirror_product(grid):
    return times(grid, mirror(grid))


def poly_mul(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] += a * b
    return out


def poly_pow(f, n):
    out = [1]
    for _ in range(n):
        out = poly_mul(out, f)
    return out


def number(grid, base):
    """The grid as f / (X^p (base-X)^q): finite grids modulo carries."""
    p = max([0] + [-x for x, _ in grid])
    q = max([0] + [-y for _, y in grid])
    total = [0]
    for (x, y), v in grid.items():
        term = poly_mul(poly_pow([0, 1], x + p), poly_pow([base, -1], y + q))
        total = [a + v * b for a, b in zip(total + [0] * len(term), term + [0] * len(total))]
    return total, p, q


def same_number(left, right, base):
    """Equality after any finite sequence of carries."""
    f, p1, q1 = number(left, base)
    g, p2, q2 = number(right, base)
    a = poly_mul(f, poly_mul(poly_pow([0, 1], p2), poly_pow([base, -1], q2)))
    b = poly_mul(g, poly_mul(poly_pow([0, 1], p1), poly_pow([base, -1], q1)))
    n = max(len(a), len(b))
    return a + [0] * (n - len(a)) == b + [0] * (n - len(b))


def reading(grid, base, x):
    """Read X as the Gaussian rational x = (re, im) and Y as base - x, exactly."""
    x = (Fraction(x[0]), Fraction(x[1]))
    y = (base - x[0], -x[1])

    def mul(u, v):
        return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    def power(z, n):
        if n < 0:
            norm = z[0] * z[0] + z[1] * z[1]
            z, n = (z[0] / norm, -z[1] / norm), -n
        out = (Fraction(1), Fraction(0))
        for _ in range(n):
            out = mul(out, z)
        return out

    re = im = Fraction(0)
    for (i, j), v in grid.items():
        a, b = mul(power(x, i), power(y, j))
        re, im = re + v * a, im + v * b
    return re, im


def gaussian(grid, base):
    """Gaussian instrument: X -> h+hi, Y -> h-hi for radix 2h."""
    h = Fraction(base, 2)
    return reading(grid, base, (h, h))


def check_finite(base):
    rng = random.Random(base)
    one = {(0, 0): 1}
    slide = {(1, -1): 1}                    # the cell X/Y
    t = {(1, 1): 1}                         # the diagonal cell XY

    for x, y in product(range(-2, 4), repeat=2):
        layer = x + y
        want = {(layer, layer): 1}
        assert mirror_product({(x, y): 1}) == want
    assert mirror_product(slide) == one

    for _ in range(200):
        g = {(rng.randint(-3, 3), rng.randint(-3, 3)): rng.randint(-9, 9) for _ in range(6)}
        g = {k: v for k, v in g.items() if v}
        turned = times(slide, g)
        assert turned == {(x + 1, y - 1): v for (x, y), v in g.items()}
        assert mirror_product(turned) == mirror_product(g)
        z, zbar = gaussian(g, base), gaussian(mirror(g), base)
        assert zbar == (z[0], -z[1])
        assert gaussian(mirror_product(g), base) == (z[0] ** 2 + z[1] ** 2, 0)
        w = gaussian(turned, base)
        assert w == (-z[1], z[0])           # multiplied by i
    assert gaussian(slide, base) == (0, 1)
    assert gaussian({(4, 0): 1}, base) == gaussian({(0, 4): 1}, base)
    assert not same_number({(4, 0): 1}, {(0, 4): 1}, base)
    assert gaussian(t, base) == (Fraction(base * base, 2), 0)
    if base == 2:
        j = {(1, 0): 1, (0, 0): -1}
        lhs = {(4, 0): 1, (0, 4): -1}
        rhs = times({(0, 0): 8}, times(j, {(0, 0): 2, (1, 1): -1}))
        assert same_number(lhs, rhs, base)
        assert same_number(times(j, j), {(0, 0): 1, (1, 1): -1}, base)
        assert same_number(times({(1, 0): 1, (0, 0): 1}, {(0, 1): 1, (0, 0): 1}),
                           {(0, 0): 1, (1, 0): 1, (0, 1): 1, (1, 1): 1}, base)

    cells = list(product((-1, 0, 1), repeat=2))
    powers = {k: {(k, -k): 1} for k in range(-4, 5)}
    found, names = 0, set()
    for digits in product((-1, 0, 1), repeat=9):
        g = {c: d for c, d in zip(cells, digits) if d}
        if g and same_number(mirror_product(g), one, base):
            found += 1
            match = [(s, k) for k, p in powers.items() for s in (1, -1)
                     if same_number(g, {c: s * v for c, v in p.items()}, base)]
            assert len(match) == 1
            names.add(match[0])
    print(f'radix {base}: X/Y slides digits along their layer and keeps the mirror product, 200 grids. '
          f'Of 19,682 small grids, {found} have mirror product unity, '
          f'all equal to a signed power of X/Y: {sorted(names)}.')
    splits = [reading(slide, base, (a, 0))[0] for a in range(1, base // 2 + 1)]
    for a in range(1, base):
        g = {(rng.randint(-2, 2), rng.randint(-2, 2)): rng.randint(1, 9) for _ in range(4)}
        assert reading(mirror(g), base, (a, 0)) == reading(g, base, (base - a, 0))
    if base > 2:
        print(f'radix {base}: X/Y reads {", ".join(str(v) for v in splits)} when X is read as 1..{base // 2} '
              f'and Y as the rest of {base}.')
    print(f'radix {base}: the Gaussian instrument reads X/Y as i, mirror as conjugate, '
          f'mirror product as squared modulus, and X^4, Y^4 alike as {gaussian({(4, 0): 1}, base)[0]}.')


# ------------------------------------------------- binary forward windows

class Window:
    """Binary digits on cells x+y < n. Two units carry one to each forward neighbour."""

    def __init__(self, n, cells=None):
        self.n = n
        self.c = [[0] * (n - x) for x in range(n)]
        for (x, y), v in (cells or {}).items():
            if 0 <= x and 0 <= y and x + y < n:
                self.c[x][y] += v
        self.sweep()

    def sweep(self):
        n, c = self.n, self.c
        for d in range(n):
            for x in range(d + 1):
                y = d - x
                v = c[x][y]
                bit = v & 1
                carry = (v - bit) // 2
                c[x][y] = bit
                if carry and d + 1 < n:
                    c[x + 1][y] += carry
                    c[x][y + 1] += carry
        return self

    def cells(self):
        return {(x, y): 1 for x in range(self.n) for y in range(self.n - x) if self.c[x][y]}

    def combine(self, other, sign):
        out = Window(self.n)
        out.c = [[a + sign * b for a, b in zip(r, s)] for r, s in zip(self.c, other.c)]
        return out.sweep()

    def __add__(self, other):
        return self.combine(other, 1)

    def __sub__(self, other):
        return self.combine(other, -1)

    def __neg__(self):
        return Window(self.n).combine(self, -1)

    def __mul__(self, other):
        return Window(self.n, times(self.cells(), other.cells()))

    def scale(self, k):
        return Window(self.n, {c: k for c in self.cells()})

    def mirror(self):
        return Window(self.n, mirror(self.cells()))

    def inverse(self):
        assert self.c[0][0] == 1
        inv, two = unity(self.n), Window(self.n, {(0, 0): 2})
        for _ in range(self.n.bit_length() + 1):
            inv = inv * (two - self * inv)
        return inv

    def key(self, depth=None):
        depth = self.n if depth is None else depth
        return tuple(self.c[d - y][y] for d in range(depth) for y in range(d + 1))

    def layer(self, d):
        return ''.join(str(self.c[d - y][y]) for y in range(d + 1))

    def first_layer(self):
        return next((d for d in range(self.n) if '1' in self.layer(d)), self.n)

    def bottom(self):
        return sum(self.c[x][0] << x for x in range(self.n))

    def left(self):
        return sum(self.c[0][y] << y for y in range(self.n))

    def gaussian(self, bits):
        """Gaussian instrument modulo 2^bits. Needs layers below 2*bits."""
        assert self.n >= 2 * bits
        re = im = 0
        for (x, y) in self.cells():
            a, b = 1, 0
            for _ in range(x):
                a, b = a - b, a + b
            for _ in range(y):
                a, b = a + b, b - a
            re, im = re + a, im + b
        return re % (1 << bits), im % (1 << bits)


def unity(n):
    return Window(n, {(0, 0): 1})


# The outside model: Y = 2 - X, one coefficient per power of X, the
# coefficient of X^k kept modulo 2^(n-k). Used only as a second opinion.

def series_trim(c, n):
    return [v % (1 << (n - k)) for k, v in enumerate(c[:n])] + [0] * max(0, n - len(c))


def series_mul(a, b, n):
    return series_trim(poly_mul(a, b), n)


def series_mirror(a, n):
    total = [0] * n
    for k, v in enumerate(a):
        if v:
            term = poly_pow([2, -1], k)
            total = [s + v * t for s, t in zip(total, term + [0] * n)]
    return series_trim(total, n)


def series_inverse(a, n):
    inv = series_trim([1], n)
    for _ in range(2 * n):
        twice = series_trim([2 * v for v in inv], n)
        inv = series_trim([s - t for s, t in zip(twice, series_mul(a, series_mul(inv, inv, n), n))], n)
    return inv


def to_series(window):
    n, total = window.n, [0] * window.n
    for (x, y) in window.cells():
        term = poly_mul(poly_pow([0, 1], x), poly_pow([2, -1], y))
        total = [s + t for s, t in zip(total, term + [0] * n)]
    return series_trim(total, n)


def symmetric(n, lo, hi, bits):
    """Symmetric grid from one bit per mirror pair on layers lo..hi-1."""
    pairs = [(d - y, y) for d in range(lo, hi) for y in range(d + 1) if d - y >= y]
    cells = {}
    for (x, y), b in zip(pairs, bits):
        if b:
            cells[(x, y)] = cells[(y, x)] = 1
    return Window(n, cells), len(pairs)


def turn_from(tau, j):
    """(1 + tau J) / (1 - tau J) for symmetric tau with empty unity cell."""
    one = unity(tau.n)
    return (one + tau * j) * (one - tau * j).inverse()


def exp_twice(k):
    """exp(2K) = sum 2^m K^m / m!. Each 2^m/m! has an odd denominator."""
    n = k.n
    total, power = Window(n), unity(n)
    for m in range(4 * n):
        f = factorial(m)
        twos = (f & -f).bit_length() - 1
        total = total + power.scale(2 ** (m - twos)) * Window(n, {(0, 0): f >> twos}).inverse()
        power = power * k
    return total


def extensions(cells, k):
    """Every layer-k word that keeps the mirror product unity through layer k.

    The new word w changes layer k of the product by w plus w reversed, so
    the layer left by the lower cells must be a palindrome with an empty
    middle, and w is then fixed up to adding a palindrome.
    """
    g = Window(k + 1, cells)
    left = (g * g.mirror()).layer(k)
    if left != left[::-1] or (k % 2 == 0 and left[k // 2] == '1'):
        return []
    pairs = [(k - y, y) for y in range((k + 1) // 2)]
    middle = [(k // 2, k // 2)] if k % 2 == 0 else []
    start = {c for c in pairs if left[c[1]] == '1'}
    out = []
    for bits in product((0, 1), repeat=len(pairs) + len(middle)):
        word = set(start)
        for (x, y), bit in zip(pairs, bits):
            if bit:
                word ^= {(x, y), (y, x)}
        if middle and bits[-1]:
            word ^= {middle[0]}
        out.append({**cells, **{c: 1 for c in word}})
    return out


def brute_prefixes(depth):
    """The same prefixes by trying every word on every layer."""
    level = [{(0, 0): 1}]
    for k in range(1, depth):
        cells = [(k - y, y) for y in range(k + 1)]
        grown = []
        for old in level:
            for bits in product((0, 1), repeat=k + 1):
                g = Window(k + 1, {**old, **{c: 1 for c, b in zip(cells, bits) if b}})
                if (g * g.mirror()).key() == unity(k + 1).key():
                    grown.append(g.cells())
        level = grown
    return level


def ones_on_layer(cells, d):
    return sum(1 for (x, y) in cells if x + y == d)


def dots(depth):
    """All mirror turns seen at this depth, built from symmetric parameters."""
    n = depth + 3
    j = Window(n, {(1, 0): 1}) - unity(n)
    _, count = symmetric(n, 1, max(depth - 1, 1), [])
    seen = set()
    for bits in product((0, 1), repeat=count):
        tau, _ = symmetric(n, 1, max(depth - 1, 1), bits)
        a = turn_from(tau, j)
        assert (a * a.mirror()).key() == unity(n).key()
        seen.update((a.key(depth), (-a).key(depth)))
    return seen


def check_forward():
    n = 16
    one = unity(n)
    x, y = Window(n, {(1, 0): 1}), Window(n, {(0, 1): 1})
    j = x - one
    assert (j * j).key() == (one - x * y).key() and j.mirror().key() == (-j).key()

    a = (one + x) * (one + y).inverse()
    assert (a * a.mirror()).key() == one.key()
    print('(1+X)/(1+Y) layers 0-7:', ' '.join(a.layer(d) for d in range(8)))
    third = pow(3, -1, 1 << n)
    assert a.bottom() == 3 and a.left() == third
    fifth = pow(5, -1, 1 << 8)
    assert a.gaussian(8) == (3 * fifth % 256, 4 * fifth % 256)
    print(f'  bottom row reads 3, left column reads 1/3 to {n} places, '
          f'Gaussian instrument reads (3+4i)/5 to 8 places.')

    for depth in range(1, 8):
        found = dots(depth)
        want = 1 if depth == 1 else 2 * 2 ** sum((d + 2) // 2 for d in range(1, depth - 1))
        assert len(found) == want
        note = ''
        if depth <= 5:
            free = [(d - b, b) for d in range(1, depth) for b in range(d + 1)]
            ratios = set()
            for bits in product((0, 1), repeat=len(free)):
                e = Window(depth + 3, {(0, 0): 1, **{c: 1 for c, b in zip(free, bits) if b}})
                ratios.add((e * e.mirror().inverse()).key(depth))
            assert ratios == found
            note = f', the same set as all {2 ** len(free)} quotients grid/mirror'
        print(f'  depth {depth}: {len(found)} mirror turns{note}')

    level, passing = [{(0, 0): 1}], []
    for k in range(1, 7):
        level = [c for g in level for c in extensions(g, k)]
        passing.append(len(level))
    assert passing[:3] == [len(brute_prefixes(d)) for d in (2, 3, 4)]
    for depth in (3, 4):
        assert {Window(7, g).key(depth) for g in level} == dots(depth)
    turns5 = dots(5)
    ghosts = [g for g in level if Window(7, g).key(5) not in turns5]
    assert {Window(7, g).key(5) for g in level if g not in ghosts} == turns5
    assert all(ones_on_layer(g, 4) % 2 for g in ghosts)
    deeper = [c for g in ghosts for c in extensions(g, 7)]
    assert not any(extensions(g, 8) for g in deeper)
    print(f'  raw search: 0/1 prefixes with mirror product unity on every layer kept, depths 2-7: {passing}.')
    print('    Seen at depths 3 and 4 they are exactly the 4 and 16 turns above.')
    print(f'    Seen at depth 5 they show {len({Window(7, g).key(5) for g in level})} patterns: the 64 turns and '
          f'{len({Window(7, g).key(5) for g in ghosts})} ghosts with an odd number of ones on layer 4.')
    print(f'    The ghosts have {len(deeper)} continuations to depth 8 and none to depth 9.')

    n = 10
    j = Window(n, {(1, 0): 1}) - unity(n)
    for depth in (4, 5):
        _, count = symmetric(n, 1, depth - 1, [])
        made = set()
        for bits in product((0, 1), repeat=count):
            m, _ = symmetric(n, 1, depth - 1, bits)
            e = exp_twice(m * j)
            assert (e * e.mirror()).key() == unity(n).key()
            made.update((e.key(depth), (-e).key(depth)))
        assert made == dots(depth)
    print('  plus or minus exp(2JM), M symmetric with empty unity cell, gives every turn at depths 4 and 5.')

    rng = random.Random(4)
    n = 12
    j = Window(n, {(1, 0): 1}) - unity(n)
    _, count = symmetric(n, 1, n, [])
    for _ in range(40):
        tau, _ = symmetric(n, 1, n, [rng.randint(0, 1) for _ in range(count)])
        a = turn_from(tau, j)
        g = Window(n, {(x, y): rng.randint(0, 1) for x in range(n) for y in range(n - x)})
        moved = a * g
        mod = 1 << n
        assert a.bottom() * a.left() % mod == 1
        assert moved.bottom() == a.bottom() * g.bottom() % mod
        assert moved.left() == a.left() * g.left() % mod
        assert (moved * moved.mirror()).key() == (g * g.mirror()).key()
        re, im = a.gaussian(6)
        assert (re * re + im * im) % 64 == 1
        assert all(ones_on_layer(a.cells(), d) % 2 == 0 for d in range(1, n))
        gamma = to_series(tau * j)
        plus = series_trim([1 + gamma[0]] + gamma[1:], n)
        minus = series_trim([1 - gamma[0]] + [-v for v in gamma[1:]], n)
        outside = series_mul(plus, series_inverse(minus, n), n)
        assert outside == to_series(a)
        assert series_mirror(outside, n) == to_series(a.mirror())
        assert series_mul(outside, series_mirror(outside, n), n) == series_trim([1], n)
        assert to_series(moved) == series_mul(outside, to_series(g), n)
    print('  40 random turns: edges read a and 1/a, a turned grid has its edges multiplied by a and 1/a, '
          'its mirror product is unchanged, and the Gaussian reading has squared modulus 1.')
    print('    Each has an even number of ones on every layer above unity.')
    print('    The outside model (Y = 2 - X) rebuilds the same 40 turns, mirror images and turned grids.')

    n = 12
    one, t = unity(n), Window(n, {(1, 1): 1})
    j = Window(n, {(1, 0): 1}) - one
    third = Window(n, {(0, 0): 3}).inverse()
    r = Window(n)
    for _ in range(n):                           # 3r + r^2 = -XY, so (3 + 2r)^2 = 9 - 4XY
        r = -((t + r * r) * third)
    p = Window(n, {(0, 0): 3}) + r + r
    g = p + j + j
    assert p.mirror().key() == p.key()
    assert (p * p).key() == (Window(n, {(0, 0): 9}) - t.scale(4)).key()
    assert (g * g.mirror()).key() == Window(n, {(0, 0): 5}).key()
    print(f'  five is a mirror product: (p + 2J) times its mirror image, p symmetric with p^2 = 9 - 4XY, '
          f'on all {n} layers.')
    print('    p + 2J layers 0-5:', ' '.join(g.layer(d) for d in range(6)))

    products = set()
    free = [(d - b, b) for d in range(1, 4) for b in range(d + 1)]
    for bits in product((0, 1), repeat=len(free)):
        g = Window(4, {(0, 0): 1, **{c: 1 for c, b in zip(free, bits) if b}})
        products.add((g * g.mirror()).key())
    whole = {k: Window(4, {(0, 0): k}).key() in products for k in (1, 3, 5, 7, -1)}
    print('  whole numbers that are a mirror product on layers 0-3 of some grid:', whole)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check_finite(10)
    check_finite(2)
    check_forward()
