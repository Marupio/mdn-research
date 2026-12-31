"""Three-axis carry sweep and direct CR extension checks in cell coordinates."""

from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb


@lru_cache(None)
def layer(d):
    return tuple((x, y, d-x-y) for x in range(d+1) for y in range(d-x+1))


def shifted(p, axis, step):
    q = list(p)
    q[axis] += step
    return tuple(q)


def sweep(grid, depth):
    """Return low settled binary digits packed in an integer, layer first."""
    counts = defaultdict(int, grid)
    bits = 0
    index = 0
    for d in range(depth):
        for p in layer(d):
            carry, digit = divmod(counts[p], 2)
            bits |= digit << index
            index += 1
            if carry and d+1 < depth:
                for axis in range(3):
                    counts[shifted(p, axis, 1)] += carry
    return bits


def derivative(grid):
    """Apply D to one real channel. The imaginary channel contributes i times this."""
    u, v = defaultdict(int), defaultdict(int)
    for p, count in grid.items():
        for axis, degree in enumerate(p):
            if not degree:
                continue
            q = shifted(p, axis, -1)
            if axis == 0:
                u[q] += degree * count
            elif axis == 1:
                v[q] += degree * count
            else:
                u[q] -= degree * count
                v[q] -= degree * count
    return u, v


def combine(a, b, sign):
    result = defaultdict(int, a)
    for p, value in b.items():
        result[p] += sign * value
    return result


def pack(a, b, depth):
    return sweep(a, depth) | (sweep(b, depth) << comb(depth+2, 3))


def next_layer_span(depth):
    """On the last output layer carries leave the window, so addition is XOR."""
    basis = {}
    for p in layer(depth):
        u, v = derivative({p: 1})
        for col in (pack(u, v, depth), pack(v, u, depth)):
            while col:
                pivot = col.bit_length()
                if pivot not in basis:
                    basis[pivot] = col
                    break
                col ^= basis[pivot]
    return basis


def contained(bits, basis):
    while bits:
        pivot = bits.bit_length()
        if pivot not in basis:
            return False
        bits ^= basis[pivot]
    return True


def passing_windows(n):
    """Join exact depth n-1 residues D(real) and -iD(imaginary)."""
    cells = [p for d in range(n) for p in layer(d)]
    left, right = defaultdict(list), defaultdict(list)
    for mask in range(1 << len(cells)):
        u, v = derivative({p: 1 for k, p in enumerate(cells) if mask >> k & 1})
        left[pack(u, v, n-1)].append((mask, u, v))
        right[pack(v, {p: -c for p, c in u.items()}, n-1)].append((mask, u, v))
    basis = next_layer_span(n)
    passes, lifts = set(), set()
    for key in left.keys() & right.keys():
        for (a, u, v), (b, s, t) in product(left[key], right[key]):
            bits = a | (b << len(cells))
            passes.add(bits)
            defect = pack(combine(u, t, -1), combine(v, s, 1), n)
            if contained(defect, basis):
                lifts.add(bits)
    return passes, lifts


def analytic_windows(n):
    """Form all polynomials in X+iY at small n and sweep them independently."""
    ranges = [range(1 << (n-d)) for d in range(n) for _ in range(2)]
    for coeffs in product(*ranges):
        re, im = {}, {}
        for d in range(n):
            a, b = coeffs[2*d:2*d+2]
            for j in range(d+1):
                p = d-j, j, 0
                re[p], im[p] = comb(d, j)*a, comb(d, j)*b
                a, b = -b, a
        yield pack(re, im, n)


def second_test(bits):
    """Coefficient of t² at the origin at depth three, directly modulo two."""
    cells = [p for d in range(3) for p in layer(d)]
    a = b = 0
    for index, (x, y, z) in enumerate(cells):
        if x+y+z != 2:
            continue
        c, d = (bits >> index) & 1, (bits >> (index + len(cells))) & 1
        if y % 2:
            c, d = d, c
        for _ in range(z):
            c, d = c ^ d, c ^ d
        a ^= c
        b ^= d
    return a == b == 0


for n in range(1, 4):
    passes, lifts = passing_windows(n)
    true = set(analytic_windows(n))
    assert true == lifts <= passes
    assert len(passes) == 4**(n*(n+1)//2 + int(n == 3))
    if n == 3:
        assert {bits for bits in passes if second_test(bits)} == true
    print(f'depth {n}: {len(passes)} pass, {len(lifts)} lift, {len(true)} analytic')

for n in range(3, 19):
    delay = (n-1).bit_length()-1
    j = 1 << delay
    witness = {(j, 0, 0): 1 << (n-1-j)}
    u, v = derivative(witness)
    assert sweep(witness, n) and not sweep(witness, n-1)
    assert not pack(u, v, n+delay-2)
    assert pack(u, v, n+delay-1)
print('depths 3..18: unchanged witnesses first fail at the predicted layer')
