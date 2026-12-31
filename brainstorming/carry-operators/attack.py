"""Independent tests for the jump law, the four-counter search and the witnesses."""

from collections import Counter
from itertools import combinations_with_replacement
from math import factorial

from packets import jump_multiple, repair


def moments(k, m):
    values = [1, 0]
    for n in range(2, m+1):
        values.append(k*(n-1)*values[-2])
    return values


def first_failure(k, m):
    """Evaluate falling factorials directly, looking for an odd denominator."""
    expected = moments(k, m)
    polynomial = [1]
    for n in range(1, m+1):
        polynomial = [u-(n-1)*v for u, v in zip([0]+polynomial, polynomial+[0])]
        fact = factorial(n)
        odd = fact//(fact & -fact)
        if sum(c*v for c, v in zip(polynomial, expected)) % odd:
            return n
    return None


def check_law():
    tested = 0
    for k in range(1, 1001):
        fail = first_failure(k, 32)
        for m in range(2, 33, 2):
            assert (fail is None or fail > m) == (k % jump_multiple(m) == 0)
            tested += 1
    for m in range(2, 81, 2):
        q = jump_multiple(m)
        for k in {q, 2*q, 7*q} | {q//j for j in range(3, m, 2) if q % j == 0}:
            assert (first_failure(k, m) is None) == (k % q == 0)
            tested += 1
    print(tested, 'divisibility comparisons passed')


def check_samples():
    for k, m in [(315, 8), (630, 8), (1575, 10)]:
        row = repair(k, m//2)
        assert len(row) == k+1 and min(row) == 1 and row[0] == row[-1] == 1
        for j, expected in enumerate(moments(k, m+1)):
            assert sum(w*(2*i-k)**j for i, w in enumerate(row)) == (expected << k)
    print('full rows independently summed at jumps 315, 630 and 1575')


def possible_layers(d, limit):
    return range(abs(d) or 2, limit+1, 2)


def search(limit):
    """Fix four displacements, then solve for the two extreme landing layers."""
    solutions = set()
    for a, b, c in combinations_with_replacement(range(-limit, limit+1), 3):
        d = -a-b-c
        if not c <= d <= limit or a == d:
            continue
        xs = (a, b, c, d)
        total = sum(x*x for x in xs)
        if total > 4*limit:
            continue
        weighted = sum(x**3 for x in xs)//3  # x^3 = x modulo 3
        for t in possible_layers(b, limit):
            for u in possible_layers(c, limit):
                s = total-t-u
                v, rem = divmod(weighted-b*t-c*u-a*s, d-a)
                if rem or v not in possible_layers(d, limit) or s-v not in possible_layers(a, limit):
                    continue
                dest = list(zip(xs, (s-v, t, u, v)))
                if sum(3*(n-x*x)**2-2*x**4 for x, n in dest) == 0:
                    solutions.add(tuple(sorted(dest)))
    return solutions


def check_four():
    rows = search(28)
    print('displacement, layer solutions', sorted(rows))
    assert rows == {((-6, 16), (0, 12), (0, 28), (6, 16))}
    raw = Counter({(0, 0): 1024})
    steps = 0
    while True:
        moves = {pos: c//4 for pos, c in raw.items() if c >= 4}
        if not moves:
            break
        for (x, n), count in moves.items():
            steps += count
            raw[x, n] -= 4*count
            for y, t in next(iter(rows)):
                raw[x+y, n+t] += count
        assert steps < 4000
    assert sum(raw.values()) == 1024 and steps == 3310
    assert max(n for (x, n), c in raw.items() if c) == 420
    assert sum(c > 0 for c in raw.values()) == 568
    print('simultaneous carries confirm 1024 settles at layer 420 in 3310 moves')


if __name__ == '__main__':
    check_four()
    check_law()
    check_samples()
