"""Finite attacks on the circle statements. Run from the repository root."""

from collections import Counter, defaultdict
from itertools import product
from math import comb, factorial, inf
from pathlib import Path
import random
import subprocess
import sys

from circle import (add, cayley, complete, counts, deadline, divide_layer,
                    error, extremal, layer, multiply, shadow, sites, square, sweep)


def positions(d, n):
    return [p for j in range(n) for p in sites(d, j)]


def support(code, places):
    return {p: 1 for j, p in enumerate(places) if code >> j & 1}


def chart(grid, d):
    """Independent integer polynomial chart, eliminating the FIRST direction."""
    zero = (0,)*(d-1)
    ans = Counter()
    for p, c in grid.items():
        term = {p[1:]: c}
        for _ in range(p[0]):
            next_term = Counter()
            for pos, v in term.items():
                next_term[pos] += 2*v
                for i in range(d-1):
                    nxt = list(pos)
                    nxt[i] += 1
                    next_term[tuple(nxt)] -= v
            term = next_term
        for pos, v in term.items():
            ans[pos] += v
    return {p: c for p, c in ans.items() if c}


def exact_certificate(a, b, tail, d, n):
    residual = error(a, b, d)
    assert chart(residual, d) == chart(tail, d)
    assert all(sum(p) >= n for p in tail)
    assert all(c % (1 << max(0, n-sum(p))) == 0 for p, c in chart(residual, d).items())


def squared_key(grid, d, n, terms, complement=False):
    """Square after elimination. Index independently by coefficient residues."""
    coeffs = chart(grid, d)
    norms = defaultdict(int)
    for p, c in coeffs.items():
        for q, v in coeffs.items():
            r = tuple(i+j for i, j in zip(p, q))
            if sum(r) < n:
                norms[r] += c*v
    if complement:
        return tuple(((j == 0)-norms[p]) % (1 << (n-sum(p))) for j, p in enumerate(terms))
    return tuple(norms[p] % (1 << (n-sum(p))) for p in terms)


def solutions(d, n):
    """Match all A² and 1-B² without making any assumption about circle lifting."""
    places = positions(d, n)
    terms = positions(d-1, n)
    index = defaultdict(list)
    for code in range(1 << len(places)):
        key = squared_key(support(code, places), d, n, terms)
        index[key].append(code)
    for code in range(1 << len(places)):
        key = squared_key(support(code, places), d, n, terms, True)
        for partner in index.get(key, ()):
            yield partner, code


def census(d, last):
    """Compare exact reachability from matching squares with every predicted deadline."""
    prev = {}
    for n in range(1, last+1):
        places = positions(d, n)
        checks = {j: set() for j in prev}
        found = {}
        total = 0
        for a, b in solutions(d, n):
            total += 1
            for j in checks:
                mask = (1 << comb(j+d-1, d))-1
                checks[j].add((a & mask, b & mask))
            if n < last:
                found[a, b] = deadline(support(a, places), support(b, places), d, n)
        for j, reached in checks.items():
            assert reached == {pair for pair, end in prev[j].items() if end >= n}
        assert total == counts(d, n)[0]
        if found:
            hist = Counter(found.values())
            assert hist[inf] == counts(d, n)[2]
            assert total-hist[n] == counts(d, n)[1]
            prev[n] = found
        summary = f"{d}D depth {n}: {total} matched pairs. Earlier prefix sets agree."
        if found:
            summary += f" Deadlines {dict(sorted(hist.items()))}"
        print(summary)


def random_permitted(d, n, rng):
    """Choose the multiples of the layer sum directly over F₂."""
    b = {}
    for j in range(2, n):
        for p in sites(d, j-1):
            if rng.getrandbits(1):
                for i in range(d):
                    q = list(p)
                    q[i] += 1
                    q = tuple(q)
                    if b.pop(q, None) is None:
                        b[q] = 1
    return b


def rotation_checks():
    rng = random.Random(171226)
    total = 0
    for d, n in [(1, 12), (2, 9), (3, 6), (4, 5)]:
        for _ in range(12):
            b = random_permitted(d, n, rng)
            for negative in (False, True):
                a, rest = complete(b, d, n, negative)
                exact_certificate(a, b, rest, d, n+1)
                assert deadline(a, b, d, n) == inf
                total += 1
            t = random_permitted(d, n, rng)
            t[(1,)+(0,)*(d-1)] = 1
            a, b, rest = cayley(t, d, n)
            exact_certificate(a, b, rest, d, n)
            assert a == complete(b, d, n)[0]
            double_a, _ = sweep(add(square(a), square(b), -1), 2, d, n)
            double_b, _ = sweep(multiply(a, add(b, b)), 2, d, n)
            assert double_a == complete(double_b, d, n)[0]
            assert min(map(sum, double_b)) == 3
            total += 2
    print(total, "completion, parameter and doubling cases in dimensions 1 to 4 passed")
    for d in (2, 3, 4):
        for k in range(1, 7):
            a = {(0,)*d: 1}
            b = {(k,)+(0,)*(d-1): 1}
            assert deadline(a, b, d, k+1) == 2*k
            assert deadline(a, b, d, 2*k) == 2*k
    print("sharp bound witnesses in dimensions 2 to 4, k = 1..6 passed")


def digit_readings():
    """Check finite differences including higher terms, and the optimal witnesses."""
    rng = random.Random(1771)
    for k in range(1, 13):
        witness = extremal(k)
        scale = 2**k * factorial(k)
        assert divide_layer(witness, 2) is None
        assert shadow(witness, k) == scale
        for j in range(-12, 22):
            assert shadow(witness, j) % scale == 0
        for _ in range(10):
            grid = {p: rng.randint(-10, 10) for p in positions(2, k+4)}
            values = [shadow(grid, j) for j in range(k+1)]
            diff = sum((-1)**(k-j) * comb(k, j) * v for j, v in enumerate(values))
            assert diff % scale == 0
            assert (diff//scale - sum(layer(grid, k).values())) % 2 == 0
    print("12 extremal products and 120 signed finite-difference parity checks passed")


def test_native(executable):
    """Compare every finite term after elimination, including the far boundary."""
    def encode(g):
        return ' '.join([str(len(g)), *(f'{x} {y}' for x, y in g)])
    one = {(0, 0): 1}
    cases = [(one, {(2, 0): 1}), (one, {(2, 0): 1, (1, 1): 1})]
    for t in ({(1, 0): 1}, {(1, 1): 1}, extremal(4)):
        for n in (4, 7, 10):
            cases.append(cayley(t, 2, n)[:2])
    for a, b in cases:
        native = subprocess.run([executable], check=True, timeout=5, cwd=executable.parent,
                                input=encode(a)+' '+encode(b)+'\n', capture_output=True, text=True)
        out = {}
        for line in native.stdout.splitlines():
            x, y, c = map(int, line.split())
            out[x, y] = c
        assert chart(out, 2) == chart(add(square(a), square(b)), 2)
        assert out == sweep(add(square(a), square(b)), 2, 2, 1+max(map(sum, out)))[0]
    print(len(cases), "complete C++ squared radii agree in the polynomial chart and digit sweep")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    if len(sys.argv) > 1:
        test_native(Path(sys.argv[1]).resolve())
    census(2, 5)
    census(3, 3)
    rotation_checks()
    digit_readings()
