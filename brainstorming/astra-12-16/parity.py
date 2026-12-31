"""Check the observation threshold for the parity of a random last row."""
from collections import Counter
from itertools import product, combinations
from math import comb
from snapshot import split


def distribution(data, sites, modulus):
    """Compare counts of readings for even and odd last rows."""
    counts = [Counter(), Counter()]
    for parity, row in data:
        values = tuple(row[i] % modulus if modulus else row[i] for i in sites)
        counts[parity][values] += 1
    if counts[0] == counts[1]:
        return "hidden"
    if counts[0].keys().isdisjoint(counts[1]):
        return "known"
    return "partial"


def sample(k, N):
    """Enumerate on the actual split stencil. Earlier contributions have been removed."""
    data = []
    for digits in product(range(2), repeat=k):
        field = split([[0]*(t+1) for t in range(k-1)] + [digits], N)
        data.append((sum(digits) % 2, [v//2**(k-1) for v in field]))
    return data


def check():
    """Verify both extremal and smaller coalitions, plus one failure of extrapolation."""
    for k, N in [(4, 8), (4, 16), (8, 16)]:
        data = sample(k, N)
        for bits in (1, 2, 3):
            r = k >> (bits-1)
            modulus = 2**bits
            selected = range(k-r, k)
            assert distribution(data, selected, modulus) == "known"
            if bits < 3:
                assert len({tuple(row[i]%modulus for i in selected)
                            for _, row in data}) == 2**k
            for j in range(r):
                largest_missing = [i for i in range(N) if i % r != j]
                assert distribution(data, largest_missing, modulus) == "hidden"
            print("k, N", k, N, "residual bits", bits, "minimum for parity", r)
        if k == 4 and N == 8:
            for count in range(9):
                for sites in combinations(range(8), count):
                    expected = "known" if len({i % 4 for i in sites}) == 4 else "hidden"
                    assert distribution(data, sites, 2) == expected
            print("All 256 coalitions checked at nominal precision")
        if k == 8:
            assert all(distribution(data, [i], None) != "known" for i in range(N))
            assert distribution(data, [7], None) == "partial"
            assert comb(8, 3) == comb(8, 2)+comb(8, 6)
            print("No individual site determines parity at full precision for k=8, N=16")
    # At four bits, all eight-source groups are either hidden or partly visible.
    # Use the actual tap weights and test all 256 input words per distinct pattern.
    distinct = set()
    for a in range(3, 9):
        k = 2**a
        for M in (2, 4, 8):
            h, D = k//8, (M-1)*k
            for i in range(M*8):
                weights = tuple(comb(D, (i-j)*h) % 16 if i >= j else 0 for j in range(8))
                if all(weights):
                    distinct.add(weights)
    for weights in distinct:
        data = [(sum(x)%2, [sum(w*y for w, y in zip(weights, x))])
                for x in product(range(2), repeat=8)]
        assert distribution(data, [0], 16) == "partial"
    print("Four bits, nonzero patterns checked", len(distinct))
    for a in range(2, 9):
        k = 2**a
        for M in (2, 4, 8):
            D = (M-1)*k
            for j in range(1, k):
                assert comb(D, j)%8 in ({4} if j in (k//4, 3*k//4)
                                       else {2, 6} if j == k//2 else {0})
    print("First block modulo eight checked through k=256 for three widths per k")


if __name__ == "__main__":
    check()
