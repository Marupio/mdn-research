"""Finite reconstructions from signed readings. Values are ordinary integers modulo 2^M."""

from math import factorial
from random import Random

from circle import add, extremal, shadow, sites, sweep


def precision(n):
    """Uniform number of bits per reading needed to restore n layers in the plane."""
    if n < 1:
        raise ValueError("positive depth required")
    return n + (n-1) - (n-1).bit_count()


def recover(values):
    """Recover n layers from readings 0,...,n-1 at the uniform precision or better."""
    n = len(values)
    if not n:
        raise ValueError("need at least one reading")
    grid = {}
    row = list(values)
    for j in range(n):
        # The j-th difference contains 2^j j!. Undo its odd part modulo 2^(n-j).
        twos = 1 << (2*j-j.bit_count())
        odd = ((1 << j) * factorial(j)) // twos
        if row[0] % twos:
            raise ValueError("readings violate the necessary difference congruence")
        coefficient = row[0] // twos * pow(odd, -1, 1 << (n-j))
        grid = add(grid, extremal(j), coefficient % (1 << (n-j)))
        row = [right-left for left, right in zip(row, row[1:])]
    return sweep(grid, 2, 2, n)


def check():
    """Exercise every binary window through depth 4 and random signed tails."""
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    rng = Random(176)
    tested = 0
    for n in range(1, 11):
        places = [p for j in range(n) for p in sites(2, j)]
        modulus = 1 << precision(n)
        if n <= 4:
            inputs = ({p: 1 for j, p in enumerate(places) if code >> j & 1}
                      for code in range(1 << len(places)))
        else:
            inputs = ({p: rng.randint(-25, 25) for j in range(n+4) for p in sites(2, j)}
                      for _ in range(24))
        for grid in inputs:
            readings = [shadow(grid, j) % modulus for j in range(n)]
            assert recover(readings)[0] == sweep(grid, 2, 2, n)[0]
            tested += 1
        witness = extremal(n-1)
        assert all(shadow(witness, j) % (modulus//2) == 0 for j in range(-20, 21))
        assert shadow(witness, n-1) % modulus == modulus//2
        assert sweep(witness, 2, 2, n)[0]
    print(tested, "reconstructions passed, with sharp precision witnesses through depth 10")
    t = {(1, 1): 1}
    readings = [shadow(t, j) % 16 for j in range(3)]
    print("XY, three layers:", readings, "->", recover(readings)[0])


if __name__ == "__main__":
    check()
