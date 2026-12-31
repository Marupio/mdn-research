"""Compare signed cell turns, direct carries and predicted first failures."""
from collections import Counter
from itertools import product
from math import inf
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "research/forward_completion"))
from windows import add, multiply, sweep

ONE = {(0, 0): 1}
S = {(1, 0): 1, (0, 0): -1}
DEPTH = 9


def mirror(z):
    return {(y, x): v for (x, y), v in z.items()}


def turn(z):
    """Signed transpose with a correction strip one layer later, from turn.md."""
    out = Counter()
    for (x, y), c in z.items():
        if x == y:
            out[x, y] -= c
            out[x+1, y] += c
        elif x > y:
            out[y, x] -= c
            for i in range(y+2, x+1):
                out[i, x+y+1-i] -= c
        else:
            out[y, x] += c
            for i in range(x+2, y+1):
                out[x+y+1-i, i] += c
    return dict(out)


def chart(z):
    """Check full signed boundary identities by eliminating Y recursively."""
    poly = Counter()
    for (x, y), c in z.items():
        coefficient = c * 2**y
        for k in range(y+1):
            poly[x+k] += coefficient
            coefficient = -coefficient * (y-k) // (2*(k+1))
    return {k: v for k, v in poly.items() if v}


def read(z):
    digits, rest = sweep(z, 2, 2, DEPTH)
    assert all(sum(p) >= DEPTH for p in rest)
    assert chart(z) == chart(add(digits, rest))
    return set(digits)


def first(sites):
    return min(map(sum, sites), default=inf)


def twos(n):
    return (n & -n).bit_length() - 1


def prediction(n, v, a, b):
    m = n-1
    if v == inf:
        return inf
    if a == v:
        return twos(n) + m*v
    if m % 2:
        return twos(n) + (m-1)*v + a
    return (m-2)*v + a + b + twos(m)-1


def verify():
    sites = [(i, k-i) for k in range(3) for i in range(k+1)]
    worst = {}
    count = 0
    for bits in product((0, 1), repeat=len(sites)):
        z = {p: 1 for p, bit in zip(sites, bits) if bit}
        v = first(z)
        a = first(read(add(z, mirror(z), -1)))
        b = first(read(add(z, mirror(z))))
        power = ONE
        for n in range(2, 11):
            power = multiply(power, z)
            g = {p: n*c for p, c in power.items()}
            defect = add(turn(g), multiply(S, g), -1)
            visible = read(defect)
            digits = read(g)
            mismatch = digits ^ {(j, i) for i, j in digits}
            level = min(first(visible), first(mismatch))
            assert {p for p in visible if sum(p) == level} == {
                p for p in mismatch if sum(p) == level}
            predicted = prediction(n, v, a, b)
            assert first(visible) == (predicted if predicted < DEPTH else inf)
            worst[n] = min(worst.get(n, inf), level)
            count += 1
    for n, observed in worst.items():
        expected = 1+twos(n) if n % 2 == 0 else min(n-1, 2+twos(n-1))
        assert observed == expected
    print(count, "power tests at depth", DEPTH, "with retained boundaries")
    print("earliest failing layers", worst)


if __name__ == "__main__":
    verify()
