"""Exact forward carries. Run directly for the two proposed heat stencils."""

from math import comb, factorial
from random import Random
from subprocess import check_output
import sys


def add(grid, pos, count):
    """Accumulate a signed count in a sparse grid of (X exponent, Y exponent)."""
    grid[pos] = grid.get(pos, 0) + count
    if not grid[pos]:
        del grid[pos]


def sweep(raw, base, stencil, depth):
    """Return settled cells below depth, all remaining counts and signed quotients."""
    assert base >= 2 and all(i >= 0 and j >= 0 and i+j for i, j in stencil)
    assert all(i >= 0 and j >= 0 for i, j in raw)
    rest, digits, trace = raw.copy(), {}, {}
    for n in range(depth):
        for i in range(n+1):
            pos = (i, n-i)
            q, d = divmod(rest.pop(pos, 0), base)
            if d:
                digits[pos] = d
            if q:
                trace[pos] = q
                for (x, y), weight in stencil.items():
                    add(rest, (i+x, n-i+y), q*weight)
    return digits, rest, trace


def row(weights):
    """Place a row from the X end to the Y end on a single total-degree layer."""
    return {(len(weights)-1-j, j): w for j, w in enumerate(weights) if w}


def pascal(k):
    return row([comb(k, j) for j in range(k+1)])


def heat(k):
    """Perturb the binary batch by the corrections in the notebook."""
    result = pascal(k)
    shifts = {6: {0: 6, 2: -4, 4: 1},
              9: {1: 2, 3: -3, 5: 1},
              45: {1: -3, 3: -12, 5: 24, 7: -3, 9: -7, 15: 1}}
    scale = {6: 2, 9: 12, 45: 2**37}
    for i, j in result:
        result[i, j] += scale[k] * shifts[k].get(abs(i-j), 0)
    return result


def score(grid, degree):
    """Sum the backward heat polynomial H_degree over all supplied counts."""
    total = 0
    for (i, j), count in grid.items():
        for a in range(degree//2+1):
            b = degree-2*a
            c = factorial(degree)//(factorial(b)*factorial(a)*2**a)
            total += count*c*(i-j)**b*(-i-j)**a
    return total


def check_trace(raw, base, stencil, depth, order):
    digits, rest, trace = sweep(raw, base, stencil, depth)
    combined = digits | rest
    assert all(sum(pos) >= depth for pos in rest)
    for degree in range(order+1):
        assert score(raw, degree) == score(combined, degree)
    if stencil == pascal(1) and base == 2:
        assert score(combined, 4)-score(raw, 4) == -4*sum(trace.values())
    recovered = combined.copy()
    for (i, j), q in trace.items():
        add(recovered, (i, j), base*q)
        for (x, y), weight in stencil.items():
            add(recovered, (i+x, j+y), -q*weight)
    assert recovered == raw


def compare_native(path, raw):
    """Compare the complete settled positive binary grid with Mdn2d."""
    data = ''.join(f'{x} {y} {n}\n' for (x, y), n in raw.items())
    native = {}
    for line in check_output([path], input=data, text=True).splitlines():
        i, j, d = map(int, line.split())
        add(native, (i, j), d)
    digits, rest, _ = sweep(raw, 2, pascal(1), 100)
    assert not rest and native == digits


def check_coarse(rng):
    """Compare fine windows before and after coarse normalization, including products."""
    pairs = 0
    for m in (2, 3, 4):
        for depth in range(1, 14):
            a, b = {}, {}
            for grid in (a, b):
                for _ in range(10):
                    n = m*rng.randrange(4)
                    j = rng.randrange(n+1)
                    add(grid, (n-j, j), rng.randrange(-50, 51))
            product = {}
            for (i, j), x in a.items():
                for (u, v), y in b.items():
                    add(product, (i+u, j+v), x*y)
            for raw in (a, b, product):
                coarse, rest, _ = sweep(raw, 2**m, pascal(m), depth)
                fine = sweep(raw, 2, pascal(1), depth)[0]
                assert sweep(coarse | rest, 2, pascal(1), depth)[0] == fine
                clipped = {pos: x % (1 << (depth-sum(pos))) for pos, x in coarse.items()}
                assert sweep(clipped, 2, pascal(1), depth)[0] == fine
                pairs += 1
    print(pairs, 'signed coarse conversions, including 39 products, passed')


def run():
    binary = pascal(1)
    for k, order, first in [(6, 5, 7), (9, 5, 11), (45, 7, 82)]:
        stencil = heat(k)
        assert min(stencil.values()) == 1 and sum(stencil.values()) == 2**k
        assert all(stencil[i, j] == stencil[j, i] for i, j in stencil)
        assert all(score(stencil, d) == 0 for d in range(1, order+1))
        assert score(stencil, order+1) != 0
        lhs = {(0, 0): 2**k}
        old, left, _ = sweep(lhs, 2, binary, first+1)
        new, right, _ = sweep(stencil, 2, binary, first+1)
        changes = sorted(set(old) ^ set(new))
        assert changes and all(sum(pos) == first for pos in changes)
        assert sum(old.values())+sum(left.values()) == 2**k
        assert sum(new.values())+sum(right.values()) == 2**k
        print(f'k={k}, first differing layer {first}, changed X exponents',
              [x for x, y in changes])
        if k == 6:
            for label, grid in [('binary', old), ('designed', new)]:
                print(label, *(''.join(str(grid.get((n-j, j), 0))
                                       for j in range(n+1)) for n in (6, 7)))
    signed = {(1, 0): 16, (0, 1): 16, (2, 0): -1, (0, 2): -1}
    digits, rest, _ = sweep({(0, 0): 30}, 30, signed, 3)
    print('30 at depth 3', digits, 'remainder', rest)
    assert sum(digits.values()) == 90 and sum(rest.values()) == -60
    rng = Random(195)
    for k, order in [(1, 3), (6, 5), (9, 5), (45, 7), (0, 1)]:
        base = 2**k if k else 30
        stencil = {0: signed, 1: binary}.get(k) or heat(k)
        for _ in range(20):
            raw = {}
            for _ in range(14):
                add(raw, (rng.randrange(7), rng.randrange(7)),
                    rng.randint(-3*base, 3*base))
            check_trace(raw, base, stencil, rng.randrange(1, k+15), order)
    print('100 signed sweeps, polynomial scores and exact boundary recovery passed')
    check_coarse(rng)
    edge, _, _ = sweep({(0, 0): 30}, 30, signed, 60)
    assert all(edge[i, 0] == edge[0, i] == 15 for i in range(4, 60))
    print('30-rule edge digits verified through layer 59')
    if len(sys.argv) > 1:
        for raw in [{(0, 0): 4}, {(0, 0): 64}, heat(6), pascal(6)]:
            compare_native(sys.argv[1], raw)
        print('4 complete binary grids match native Mdn2d')


if __name__ == '__main__':
    run()
