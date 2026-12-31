"""Independent checks using univariate coefficients and direct moment sums."""

from itertools import product
from math import comb


def first_binary_layer(coeff):
    """Find the first observed binary discrepancy in the Y = 2-X chart."""
    k = len(coeff)-1
    values = []
    for i in range(k+1):
        c = sum(coeff[j]*comb(j, k-i)*(-1)**(j-k+i)*2**(k-i)
                for j in range(k-i, k+1))
        if c:
            values.append(i+(abs(c) & -abs(c)).bit_length()-1)
    return min(values, default=None)


def weights(k):
    if k == 6:
        return [1, 8, 7, 32, 7, 8, 1]
    if k == 9:
        return [1, 9, 48, 48, 150] + [150, 48, 48, 9, 1]
    half = [1, 45, 990, 14190, 148995, 1221759, 8145060, 45379620,
            215553195, 886163135, 3190187286, 10150595910, 28760021745,
            73006209045, 166871334960, 482306379056, 646626422970,
            1103068603890, 753811820636, 2026045316604, 6468405713454,
            2124388308486, 3704398503384]
    return half+half[::-1]


def moments(k, counts, top):
    """Raw moments for the full redistribution divided by the packet count."""
    out = []
    for j in range(top+1):
        s = sum(w*(k-2*i)**j for i, w in enumerate(counts))
        m, r = divmod(s, 1 << k)
        assert not r
        out.append(m)
    return out


def enumerate_symmetric(k):
    """Enumerate every nonnegative symmetric row of mass 2**k."""
    def fill(remaining, length):
        if not length:
            if not remaining:
                yield []
            return
        for x in range(remaining+1):
            for tail in fill(remaining-x, length-1):
                yield [x]+tail
    for half in fill(1 << (k-1), k//2+1):
        if k % 2:
            yield half+half[::-1]
        else:
            yield half[:-1]+[2*half[-1]]+half[-2::-1]


def coarse_windows(m, depth):
    """Generate every restricted binary chart for layers 0 to depth-1."""
    cells = [(d, i) for d in range(0, depth, m) for i in range(d+1)]
    alphabets = [range(1 << min(m, depth-d)) for d, i in cells]
    seen = set()
    for digits in product(*alphabets):
        chart = [0]*depth
        for (d, i), a in zip(cells, digits):
            for j in range(d-i+1):
                chart[i+j] += a*comb(d-i, j)*(-1)**j*2**(d-i-j)
        value = tuple(x % 2**(depth-j) for j, x in enumerate(chart))
        assert all(x % 2**min((-j) % m, depth-j) == 0
                   for j, x in enumerate(value))
        assert value not in seen
        seen.add(value)
    assert len(seen) == 2**sum(max(0, depth-j-((-j) % m)) for j in range(depth))
    print(f'm={m}, depth {depth}, {len(seen)} distinct coarse images')


def audit_constructed_rows():
    """Only take rows from the designer. Test translated heat polynomials by recurrence."""
    from design import design

    def values(x, t, degree):
        seq = [1, x]
        for j in range(1, degree):
            seq.append(x*seq[-1]-j*t*seq[-2])
        return seq

    for degree, k, step in [(4, 6, 2), (6, 45, 6), (8, 315, 16), (10, 1575, 40)]:
        row = design(k, degree//2, step)
        assert len(row) == k+1 and row[0] == 1 and row == row[::-1]
        assert all(type(n) is int and n > 0 for n in row)
        for x, t in [(0, 0), (-3, 7), (8, 10)]:
            net = [-(1 << k)*h for h in values(x, t, degree+2)]
            for j, count in enumerate(row):
                for i, h in enumerate(values(x+k-2*j, t+k, degree+2)):
                    net[i] += count*h
            assert not any(net[:-1]) and net[-1]
        print(f'k={k}, translated heat tests through degree {degree+1} passed')


def run():
    for k in range(1, 7):
        hits = []
        for w in enumerate_symmetric(k):
            if (sum(x*(k-2*i)**2 for i, x in enumerate(w)) == k*2**k and
                    sum(x*(k-2*i)**4 for i, x in enumerate(w)) == 3*k*k*2**k):
                hits.append(w)
        print(f'k={k} matches', hits)
        assert hits == ([] if k < 6 else [weights(6), [2, 2, 22, 12, 22, 2, 2]])
    for k, layer in [(6, 7), (9, 11), (45, 82)]:
        w = weights(k)
        expected = [1, 0, k, 0, 3*k*k, 0]
        if k == 45:
            expected.extend([15*k**3, 0])
        assert moments(k, w, len(expected)-1) == expected
        diff = [x-comb(k, j) for j, x in enumerate(w)]
        assert first_binary_layer(diff) == layer
        print(f'k={k}, moments', expected, 'chart detects layer', layer)
    for m, n in [(2, 2), (2, 4), (2, 5), (3, 5), (4, 6)]:
        coarse_windows(m, n)
    for d in range(2*9*5*384):
        assert (d**4-d*d) % 3 == (d**6-d*d) % 5 == 0
        assert d*d*(d*d-1)*(d*d-4) % 9 == 0
        if d % 2:
            assert (d*d-1)*(d*d-9) % 384 == 0
        else:
            assert d*d*(d*d-4) % 192 == 0
    print('congruences passed over a common period')
    for d in range(7*25):
        assert (d**8-d*d) % 7 == 0
        assert d*d*(d*d-1)**2*(d*d-4)**2 % 25 == 0
    audit_constructed_rows()


if __name__ == '__main__':
    run()
