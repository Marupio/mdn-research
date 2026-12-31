"""Quarter turns by recurrence, digit footprints and finite carry sweeps."""
from collections import Counter
from itertools import product
from math import comb


def combine(*terms):
    """Accumulate integer multiples of input displays without losing negatives."""
    result = Counter()
    for weight, cells in terms:
        for site, count in cells.items():
            result[site] += weight*count
    return {site: count for site, count in result.items() if count}


def shift(cells, i, j):
    return {(x+i, y+j): c for (x, y), c in cells.items()}


def chart(cells, base=2):
    """Independent exact equality test by clearing Y with the carry relation."""
    poly = Counter()
    for (x, y), c in cells.items():
        for k in range(y+1):
            poly[x+k] += c*comb(y, k)*base**(y-k)*(-1)**k
    return {i: c for i, c in poly.items() if c}


def images(b, r, n):
    """Compute J(X^k) from X²=bX−T, tracking signed counts on the grid."""
    rows = [{(1, 0): 1, (0, 0): -r},
            {(1, 0): r, (0, 0): -1-r*r}]
    for k in range(2, n+1):
        rows.append(combine((b, rows[-1]), (-1, shift(rows[-2], 1, 1))))
    return rows


def apply(cells, b, rows):
    return combine(*[(c, rows[i]) for i, c in chart(cells, b).items()])


def footprint(x, y):
    """Direct signed binary rule on a single digit."""
    if x == y:
        return {(x, y): -1, (x+1, y): 1}
    if y > x:
        return {(j, i): -c for (i, j), c in footprint(y, x).items()}
    cells = {(y, x): -1}
    for i in range(y+2, x+1):
        cells[i, x+y+1-i] = -1
    return cells


def turn(cells):
    return combine(*[(c, footprint(*site)) for site, c in cells.items()])


def sweep(cells, depth):
    """Return both standard digits and the entire signed outgoing boundary."""
    remaining = Counter(cells)
    digits = {}
    for k in range(depth):
        for x in range(k+1):
            y = k-x
            q, d = divmod(remaining.pop((x, y), 0), 2)
            if d:
                digits[x, y] = d
            if q:
                remaining[x+1, y] += q
                remaining[x, y+1] += q
    assert chart(cells) == chart(combine((1, digits), (1, remaining)))
    return digits, remaining


def verify():
    pairs = 0
    for b in range(2, 51):
        for r in range(b):
            if (1+r*r) % b:
                continue
            pairs += 1
            rows = images(b, r, 14)
            for degree in range(13):
                for x in range(degree+1):
                    cell = {(x, degree-x): 1}
                    first = apply(cell, b, rows)
                    second = apply(first, b, rows)
                    assert not chart(combine((1, cell), (1, second)), b)
                    for k, coefficient in chart(first, b).items():
                        assert coefficient % b**max(0, degree-k) == 0
                    if b == 2:
                        assert chart(first) == chart(turn(cell))
    print(pairs, "admissible radix/root pairs, 91 cells each")
    sites = [(x, k-x) for k in range(4) for x in range(k+1)]
    for bits in product((0, 1), repeat=len(sites)):
        start = {site: 1 for site, bit in zip(sites, bits) if bit}
        digits = start
        for step in range(1, 5):
            digits, boundary = sweep(turn(digits), 4)
            assert all(i+j >= 4 for i,j in boundary)
            if start and step == 1:
                k = min(map(sum, start))
                assert {(x,y) for x,y in digits if x+y <= k} == {
                    (y,x) for x,y in start if x+y == k}
            if step == 2:
                assert digits == sweep(combine((-1, start)), 4)[0]
        assert digits == start
    print("1024 complete four-layer states, with boundary certificates")


if __name__ == '__main__':
    verify()
