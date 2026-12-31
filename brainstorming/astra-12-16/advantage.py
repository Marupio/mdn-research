"""Exact parity prediction probabilities when the last row is uniform."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def sensor_weights(k, width, i):
    """Get the integer weights after subtracting earlier layers and scaling."""
    return [comb(width-k, i-j) % 16 if i >= j else 0 for j in range(k)]


def accuracy(differences, size):
    """Best prediction rate, using the majority parity in each observed class."""
    return Fraction(size + sum(abs(d) for d in differences.values()), 2*size)


def eight_taps():
    """Check every fully supported single-class pattern in the four-bit proof."""
    patterns = set()
    for a in range(3, 9):
        k = 2**a
        for M in (2, 4, 8):
            h, D = k//8, (M-1)*k
            for i in range(M*8):
                weights = tuple(comb(D, (i-j)*h) % 16 if i >= j else 0 for j in range(8))
                if all(weights):
                    patterns.add(weights)
    for weights in patterns:
        signed = Counter()
        for row in product(range(2), repeat=8):
            value = sum(x*y for x, y in zip(row, weights)) % 16
            signed[value] += (-1)**sum(row)
        assert accuracy(signed, 256) == Fraction(3, 4)
    print("Single-class exact accuracy 3/4 for", len(patterns), "distinct tap patterns")


def sixteen_sources():
    """Enumerate all 2**16 words and measure the best votes at four placements."""
    k, N = 16, 32
    weights = [sensor_weights(k, N, i) for i in range(12, 16)]
    tables = [Counter() for _ in range(4)]
    for row in product(range(2), repeat=k):
        values = tuple(sum(x*y for x, y in zip(row, c)) % 16 for c in weights)
        for s, table in enumerate(tables, 1):
            table[values[-s:]] += (-1)**sum(row)
    rates = [accuracy(table, 2**k) for table in tables]
    assert rates == [Fraction(1, 2), Fraction(5, 8), Fraction(3, 4), Fraction(1)]
    print("65,536 rows at N=32, rates with 1 to 4 sites", *rates)


if __name__ == "__main__":
    eight_taps()
    sixteen_sources()
