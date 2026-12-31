"""Exact counts of equiprobable switch words, grouped by visits to each height."""

from collections import Counter
from itertools import product
from math import comb
from chain import heights, classify


def routes(counts, start, end):
    """Count walks with specified visits and endpoints, via ordered departure lists."""
    ways = 1
    down = 0
    for j, c in enumerate(counts):
        out = c - int(j == end)
        up = out-down
        if min(up, down) < 0 or (j == len(counts)-1 and up):
            return 0
        if j != end and (up if j < end else down) == 0:
            return 0
        ways *= comb(out - int(j != end), up - int(j < end))
        down = up - int(j >= start) + int(j >= end)
    return ways


def total(counts):
    """Sum over every possible first and last height."""
    levels = range(len(counts))
    return sum(routes(counts, s, t) for s in levels for t in levels)


def candidates(m, r, k):
    """Generate visit profiles by the triangular chart divisibility conditions."""
    c = []
    left = [1 << (m-k-1)]*2
    def extend(i):
        if i > r:
            if not any(left):
                yield tuple(v << k for v in c)
            return
        step = 1 << i if i else 2
        residue = -sum((-1)**(i-j)*comb(r-j, i-j)*v for j, v in enumerate(c)) if i else 1
        parity = i % 2
        if i+2 > r:
            trial = [left[parity]] if left[parity] % step == residue % step else []
        else:
            trial = range(residue % step or step, left[parity]-(r-i)//2+1, step)
        for v in trial:
            if v <= 0:
                continue
            c.append(v)
            left[parity] -= v
            yield from extend(i+1)
            left[parity] += v
            c.pop()
    yield from extend(0)


def count(m):
    """Return counts of finite and total feasible words on 2^m links."""
    finite = sum(total([comb(r, j) << (m-r) for j in range(r+1)]) for r in range(1, m+1))
    feasible = sum(total(c) for r in range(1, m+1) for k in range(m-r+1)
                   for c in candidates(m, r, k))
    return finite, feasible


def direct(m):
    """Compare the complete endpoint and visit histograms for small m."""
    n = 2**m
    frequency = Counter()
    answers = Counter()
    for w in product("+-", repeat=n-1):
        path = heights(w)
        c = tuple(path.count(i) for i in range(max(path)+1))
        frequency[c, path[0], path[-1]] += 1
        answers[classify(w, n)[0]] += 1
    assert sum(total(c) for c in {c for c, s, t in frequency}) == 2**(n-1)
    for (c, s, t), value in frequency.items():
        assert routes(c, s, t) == value
    return answers["finite"], answers["finite"]+answers["infinite"]


if __name__ == "__main__":
    for m in range(1, 7):
        f, g = count(m)
        n = 2**m
        if m <= 4:
            assert (f, g) == direct(m)
        print(n, "finite", f, "infinite only", g-f, "any", g,
              "out of", 2**(n-1), "finite among feasible", round(f/g, 6))
