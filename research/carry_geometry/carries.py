"""Finite frontiers for nonnegative MDN carries, in any base and dimension."""

from collections import Counter
from fractions import Fraction
from math import comb


def advance(front, base):
    """Return settled digits on this layer and the whole incoming next layer."""
    if base < 2:
        raise ValueError("base must be at least two")
    digits = {}
    following = Counter()
    for site, amount in front.items():
        if amount < 0:
            raise ValueError("a positive-carry frontier must be nonnegative")
        count, digit = divmod(amount, base)
        if digit:
            digits[site] = digit
        if count:
            for axis in range(len(site)):
                child = list(site)
                child[axis] += 1
                following[tuple(child)] += count
    return digits, dict(following)


def frontiers(seed, base, dimension, last):
    """Yield incoming layers zero through last for a single origin pile."""
    if dimension < 1 or seed < 0 or last < 0 or base < 2:
        raise ValueError("invalid base, dimension, seed, or cutoff")
    current = {(0,) * dimension: seed} if seed else {}
    for layer in range(last + 1):
        yield current
        if layer < last:
            _, current = advance(current, base)


def capacity(layer, base, dimension):
    """Bound the weighted sum of all stable digits on this and later layers."""
    if not (2 <= base < dimension) or layer < 0:
        raise ValueError("capacity requires dimension > base >= 2 and layer >= 0")
    r = Fraction(base, dimension)
    degree = dimension - 1
    return (base - 1) * sum(
        comb(layer + degree, degree - k) * r**k / (1 - r)**(k + 1)
        for k in range(degree + 1)
    )


def main():
    """Print the finite witnesses used in the classification."""
    for dimension, seed, last in ((3, 7, 5), (3, 8, 6), (3, 12, 11),
                                  (4, 4, 5), (4, 8, 7), (5, 4, 5)):
        print(f"dimension {dimension}, binary seed {seed}")
        data = list(frontiers(seed, 2, dimension, last))
        print("  units on incoming layers:", [sum(f.values()) for f in data])
        if (dimension, seed) in ((3, 12), (4, 8)):
            print("  last layer capacity:", capacity(last, 2, dimension))
        if (dimension, seed) == (5, 4):
            print("  units at (1,1,1,1,1):", data[5][(1,) * 5])


if __name__ == "__main__":
    main()
