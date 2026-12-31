"""Exact certificates and finite attacks. Run with python3 -B check.py [--native]."""

import argparse
import json
from collections import defaultdict
from itertools import product
from math import comb
from pathlib import Path
import subprocess
import sys
import tempfile

from mdn import WEIGHTS, DELTA, adjacent, borders, centre, period_sets, shifts, weight

ROOT = Path(__file__).resolve().parents[2]
S = 125_000_000
T = 2*S


def raw(n, k):
    """Unsigned interior coefficient on -8..0, valid for every n>=1."""
    return comb(2*n+k+7, 9)-10*comb(n+k+7, 9)


def differences(n, p, j):
    """Backward differences obtained directly from the nine bottom entries."""
    r = [raw(n+p, k)-raw(n, k) for k in range(-8, 1)]
    for _ in range(j):
        r = [b-a for a, b in zip(r, r[1:])]
    return r


def triangle(n):
    """Read the canonical 45 digits, including zeros, on the finite input."""
    r = [(-1 if k % 2 else 1)*raw(n, k) for k in range(-8, 1)]
    out = {}
    for j in range(9):
        for k, v in enumerate(r, j-8):
            out[k-2, -k-8+j] = (v+4) % 10-4
        c = [(v+4)//10 for v in r]
        r = [a+b for a, b in zip(c, c[1:])]
    assert len(out) == 45 and not r
    return out


def native():
    """Use the existing project's finite C++ probe and library with a temporary binary."""
    library = ROOT/'build/fraxis'
    with tempfile.TemporaryDirectory() as work:
        probe = Path(work)/'probe'
        subprocess.run(['g++', '-std=c++17', '-O1', '-I', ROOT/'library/include',
                        ROOT/'research/general_products/backend_probe.cpp', '-L', library,
                        '-Wl,-rpath,'+str(library), '-lmdn', '-o', probe], check=True, timeout=30)
        for n in (1, 2, 4, 9, 12, 20):
            data = json.loads(subprocess.check_output([probe, str(n-1), '2', '8'], timeout=10))
            for name in ('product', 'reverse'):
                grid = defaultdict(int, {tuple(row[:2]): row[2] for row in data[name]})
                for layer in range(-10, -1):
                    for x, y in list(grid):
                        if x+y == layer:
                            carry = (grid[x, y]+4)//10
                            grid[x, y] -= 10*carry
                            grid[x+1, y] += carry
                            grid[x, y+1] += carry
                assert all(grid[pos] == v for pos, v in triangle(n).items())
    print('Native 2D probe: 6 counts, both orders, 540 triangle digits passed.')


def check_phases():
    """Certify all counts by polynomial interpolation, then check finite witnesses."""
    for p, step in ((T, 1), (S, 2)):
        tests = 0
        for j in range(9):
            for u in range(1, 10-j):
                row = differences(step*u, p, j)
                assert all(v % 10**(j+1) == 0 for v in row)
                tests += len(row)
        assert tests == 285
    for n in range(1, 4):
        assert 3*differences(n, S, 6)[-1] == S*(4-3*n*n-3*S*n-S*S)
    for p in (1, 2, S, T):
        assert differences(1, p, 8) == [-8*p]
    for n in range(1, 37):
        assert triangle(n) == triangle(n+T)
        assert (triangle(n) == triangle(n+S)) == (n % 2 == 0)
        poly = [1]
        for _ in range(10):
            out = [0]*(len(poly)+n-1)
            for i, v in enumerate(poly):
                for j in range(n):
                    out[i+j] += v
            poly = out
        for k in range(-8, 1):
            pos = 2*n+k-2
            assert raw(n, k) == (poly[pos] if pos >= 0 else 0)
    for half in (2, 4, 6, 10):
        def label(i):
            return i % (half if i % 2 == 0 else 2*half)
        for length in range(1, 6*half+2):
            sets = {shifts(tuple(label(i+t) for t in range(length))) for i in range(2*half)}
            assert len(sets) == 1+(length % (2*half) == half+1)
    print('Plane: 570 rectangular divisibilities, sixth-difference witness,')
    print('36 finite convolutions and triangles, four reduced cycles passed.')


def grid_centre(d, n, fixed=False):
    """Explicit finite convolution, representing positions by full coordinate tuples."""
    grid = {(0,)*d: 1}
    for axis in range(d):
        factor = defaultdict(int)
        start = tuple(-int(i == axis) for i in range(d))
        layer = {start: 1}
        for step in range(n+1 if fixed else n):
            if not fixed or step == n:
                for cell, value in layer.items():
                    factor[cell] += value
            nxt = defaultdict(int)
            for cell, value in layer.items():
                for i in range(d):
                    if i != axis:
                        child = list(cell)
                        child[axis] -= 1
                        child[i] += 1
                        nxt[tuple(child)] -= value
            layer = nxt
        out = defaultdict(int)
        for a, x in grid.items():
            for b, y in factor.items():
                out[tuple(u+v for u, v in zip(a, b))] += x*y
        grid = out
    assert all(sum(site) == -d for site in grid)
    return grid.get((-1,)*d, 0)


def franel_window():
    """Use the Franel recurrence and the notebook's exact identity, no base-five rule."""
    # Unsigned Franel numbers. Cross-check against their defining sums.
    f = [1, 2]
    for n in range(2, 445):
        x, rem = divmod((7*n*(n-1)+2)*f[-1]+8*(n-1)**2*f[-2], n*n)
        assert rem == 0
        f.append(x)
    for n in (0, 1, 2, 3, 15, 325, 424, 425, 444):
        assert f[n] == sum(comb(n, k)**3 for k in range(n+1))
    digits = [None]
    for n in range(1, 445):
        signed = (-1)**n*((3*n+1)*f[n]-(24*n-16)*f[n-1])
        x, rem = divmod(n*n*(12-signed), 12)
        assert rem == 0 and x % 10 == centre(3, n)
        digits.append(x % 10)
    answers = [shifts(digits[t:t+100]) for t in (325, 335, 345)]
    assert answers == [(), (90,), (80, 90)]
    print('Exact Franel identity through 444. Three specified windows:', answers)


def check_centres():
    """Cross-check tables, all-length algorithm on small inputs, and the proposed slide."""
    sys.path.insert(0, str(ROOT))
    from research.carry_geometry.triple_fractions import triple
    for d in (3, 4):
        w = [grid_centre(d, r, True) % 5 for r in range(5)]
        c = [grid_centre(d, r) for r in range(5)]
        assert tuple(w) == WEIGHTS[d]
        assert tuple((v-r**(d-1)) % 5 for r, v in enumerate(c)) == DELTA[d]
        print('Axes', d, 'raw', c, 'weights', w)
    for n in range(1, 11):
        c = grid_centre(3, n)
        assert c == triple(n, n, n)[-1, -1, -1]
        assert c % 10 == centre(3, n)
    franel_window()
    for n in range(20, 501):
        h = 5
        while 20*h <= n:
            h *= 5
        H = 5*h
        while H <= n:
            H *= 5
        J = 3*H+2*h
        letters = bytes(centre(3, i) for i in range(J-n, J+h))
        assert centre(3, J-1) != (J-1)**2 % 10
        for t in range(1, h+1):
            for b in range(n % 10 or 10, h+1, 10):
                assert (letters[t:t+b] == letters[t+n-b:t+n]) == (b <= t)
    expected = {(), (90,), (80, 90), (98,), (90, 98), tuple(range(10, 100, 10))}
    assert set(period_sets(3, 100)) == expected
    for d in range(2, 22):
        for n in (1, 2, 5, 13, 24, 26):
            answer = period_sets(d, n)
            for p, start in answer.items():
                assert shifts(bytes(centre(d, i) for i in range(start, start+n))) == p
            assert set(answer) == set(period_sets(d+20, n))
    # Independent language coverage for paired weights: scan actual positive m.
    for d in (3, 4):
        pairs = {(weight(d, m), weight(d, m+1)) for m in range(1, 3126)}
        assert pairs == set(adjacent(d))
        print('Axes', d, 'reachable weight pairs:', len(pairs))
        digits = bytes(centre(d, i) for i in range(1, 4001))
        for n in range(1, 36):
            exact = set(period_sets(d, n))
            finite = {shifts(digits[i:i+n]) for i in range(len(digits)-n+1)}
            assert finite == exact
    print('Centre checks: project triple() through 10, slides 20..500,')
    print('20 dimension classes and direct 4000-letter scans through length 35 passed.')


def four_sets(k):
    """All shift sets at 10*5^k by reduced weight comparisons, with no candidate pruning."""
    q = 2*5**k
    size = 5**(k+1)
    low = [weight(4, i) for i in range(size)]
    found = set()
    # Multiplying a whole weight word by one unit changes no comparison.
    ratios = {b*pow(a, -1, 5) % 5 for a, b in adjacent(4)}
    for r in ratios:
        word = bytes(low+[a*r % 5 for a in low])
        for s in range(size):
            found.add(tuple(sorted(5*(q-b) for b in borders(word[s:s+q]) if b % 2 == 0)))
    return found


def chosen_start(k, selected):
    """Encode a permitted exponent set as the first exceptional-slot index."""
    if not selected:
        return 0
    digits = [0 if i < selected[0] else 3 for i in range(k)]
    for v in selected:
        if v == selected[0] and v+1 in selected:
            digits[v] = 2
        else:
            digits[v] = 1
            if v+1 < k:
                digits[v+1] = 2
    return sum(a*5**i for i, a in enumerate(digits))


def check_four():
    """Test the entire predicted language, not only its cardinality."""
    counts = []
    for k in range(5):
        size = 10*5**k
        expected = set()
        for bits in product((0, 1), repeat=k):
            v = [i for i, b in enumerate(bits) if b]
            if any(a+1 == b for a, b in zip(v[1:], v[2:])):
                continue
            periods = tuple(sorted(size-10*5**i for i in v))
            expected.add(periods)
            start = 5*chosen_start(k, v)+4
            w = bytes(centre(4, n) for n in range(start, start+size))
            assert tuple(size-b for b in borders(w)) == periods
        assert four_sets(k) == expected
        if k <= 2:
            assert set(period_sets(4, size)) == expected
        counts.append(len(expected))
    assert counts == [1, 2, 4, 7, 12]
    print('Four axes at 10*5^k, k=0..4, all sets and witnesses:', counts)


def valuation(i, prime):
    """Exponent of prime in the positive integer i."""
    assert i > 0
    v = 0
    while i % prime == 0:
        v += 1
        i //= prime
    return v


def light_sets(q, n):
    """All one-light period sets by residue and the one undetermined light."""
    modulus = 1
    while modulus <= n:
        modulus *= q
    return {frozenset(shifts(bytes(valuation(i, q) % 2 for i in range(s, s+n))))
            for s in range(1, q*q*modulus+1)}


def light_pair_sets(n):
    """CRT permits every 2-track start class to meet every 3-track class."""
    return {s & t for s in light_sets(2, n) for t in light_sets(3, n)}


def binary(i):
    """Bit displayed at positive index i in the slow-growth binary word."""
    if i % 4:
        j = (None, 2, 4, 3)[i % 4]
    else:
        k = valuation(i, 2)-2
        j = (1 << k)+4+((i >> (k+3)) % (1 << k))
    return (i >> j) & 1


def check_counterexamples():
    """Check cross-window spacing and the bit-flip test, including small shifts."""
    table = {}
    for n in list(range(1, 41))+[50, 64, 100, 128, 200]:
        sets = light_pair_sets(n)
        lengths = sorted({n-p for periods in sets for p in periods} | {n})
        for b, c in zip(lengths, lengths[1:]):
            assert 36*(c-b) > b*b
        if n <= 15:
            seq = [2*(valuation(i, 2) % 2)+valuation(i, 3) % 2
                   for i in range(1, 36*32*27+n)]
            assert sets == {frozenset(shifts(seq[i:i+n])) for i in range(len(seq)-n+1)}
        if n in (5, 10, 20, 40, 64, 100, 128, 200):
            table[n] = (len(sets), lengths[:-1])
    print('Two lights, exact (count, candidate overlaps):', table)
    for p in range(1, 1025):
        a = valuation(p, 2)
        bad = 0
        for t in range(1, 513):
            bad = bad+1 if binary(t) == binary(t+p) else 0
            assert bad < 32*(a+1)**2
    for a in range(2, 257):
        if a < 5:
            m, t = 4, (1, 3, 2)[a-2]
        else:
            k = (a-4).bit_length()-1
            m = 2**(2*k+3)
            t = 2**(k+2)*(1+2*(a-4-2**k))
        assert 2**a % m == 0 and m <= 32*(a+1)**2
        for i in (t, t+m, t+3*m):
            for odd in (1, 3, 7):
                assert binary(i) != binary(i+odd*2**a)
    print('Binary: shifts 1..1024, and reserved classes through bit 256 passed.')


def check_doubling():
    """Exhaust small finite configurations of the two branches, with overlapping copies."""
    sample = '1100110'*2+'0110'
    assert [shifts(sample[i:i+13]) for i in (0, 1, 4, 5)] == [
        (7, 11, 12), (7, 11), (11, 12), (11,)]
    count = 0
    for word in product((0, 1), repeat=12):
        for d in range(1, 6):
            B = next((i for i in range(len(word)-d) if word[i] != word[i+d]), None)
            if B is None:
                continue
            U = 2
            for delta in range(U, B-1):
                start = B-U
                other = start+d+delta
                if other+U > len(word) or word[start:B] != word[other:other+U]:
                    continue
                for s in (1, 2):
                    r = delta+s
                    if r > B:
                        continue
                    small = {word[t:t+s] for t in range(start, B-s+1)}
                    nested = {word[t+d:t+d+r] for t in range(start, B-s+1)}
                    # Only the r-pieces generated by the third copy are needed.
                    if not nested.issubset({word[t:t+r] for t in range(B-r+1)}):
                        continue
                    windows = [word[t:t+d+r] for t in range(B-r+1)]
                    yes = {shifts(w) for w in windows}
                    no = {shifts(word[t:t+d+r]) for t in range(start, B-s+1)}
                    assert all(d in p for p in yes) and all(d not in p for p in no)
                    assert min(len(yes), len(no)) >= len({shifts(w) for w in small})
                    count += 1
    assert count > 0
    print('Finite doubling configurations checked:', count)


def check_sparse():
    """Check the run charges on all binary prefixes and the mixed-border bounds on samples."""
    tests = 0
    for seq in product((0, 1), repeat=13):
        runs = []
        start = 0
        for i, err in enumerate(seq+(1,)):
            if err:
                if i > start:
                    runs.append((start, i))
                start = i+1
        for stop in (2, 4, 8):
            prefix = next((a for a, b in runs if b-a >= stop), None)
            if prefix is None:
                continue
            for k in range(stop.bit_length()-1):
                h = 2**k
                big = [(a, b) for a, b in runs if b-a >= h]
                if len(big) < 2:
                    continue
                gap = min(c-b for (_, b), (c, _) in zip(big, big[1:]))
                shorter = prefix-sum(b-a for a, b in big if a < prefix)
                added = sum(b-a for a, b in big if a < prefix and b-a < 2*h)
                assert gap*added <= 2*h*shorter
                tests += 1
    print('Finite run charging inequalities:', tests)
    for slow in (False, True):
        seq = bytearray()
        for i in range(1, 1025):
            a = valuation(i, 2)
            seq.append(1+2*(a % 2)+valuation(i, 3) % 2)
            seq.extend(bytes(2**(a-((a+1).bit_length()-1 if slow else 0))))
        for n in (17, 48, 97, 160):
            for start in range(len(seq)-n+1):
                w = seq[start:start+n]
                for b in borders(w):
                    t = b-w[:b].count(0)
                    if t == 0:
                        continue
                    m = n-b-w[:n-b].count(0)
                    v = valuation(m, 2)
                    assert t*t < 36*m and t < 4*2**v
                    assert 2*b <= 2*t+2*(t+1)+v*(t+1)+2*(2**v-1)
                    exponent = v-1-((v+1).bit_length()-1 if slow else 0)
                    assert (n-b) % 2**max(0, exponent) == 0
    print('Both coloured sparse words: mixed-border inequalities on 1024 markers passed.')


def main():
    """Run exact tests, optionally compiling the two-dimensional probe in a temp directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native', action='store_true', help='link the existing fraxis C++ build')
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('These certificates require assertions. Omit -O.')
    check_counterexamples()
    check_doubling()
    check_sparse()
    check_phases()
    if args.native:
        native()
    check_centres()
    check_four()
    print('All requested checks passed.')


if __name__ == '__main__':
    main()
