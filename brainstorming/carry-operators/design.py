"""Design a positive integer stencil on a specified layer by moment correction."""

from math import comb, isqrt, prod
from fractions import Fraction


def coordinates(nodes, rhs):
    """Return weights on the given displacements for prescribed even moments."""
    for x in nodes:
        polynomial = [1]
        for y in nodes:
            if y != x:
                polynomial = [a-y*y*b for a, b in zip([0]+polynomial, polynomial+[0])]
        numerator = sum(a*b for a, b in zip(polynomial, rhs))
        denominator = prod(x*x-y*y for y in nodes if y != x)
        yield Fraction(numerator, denominator)


def targets(k, r):
    """Moments of one half of the symmetric row, splitting a centre equally."""
    return [(1 << (k-1))*k**a*prod(range(1, 2*a, 2)) for a in range(r+1)]


def central(k, r):
    return list(range(k % 2, k % 2 + 2*r+1, 2))


def feasible_lattice(k, r):
    """Necessary divisibility test, allowing negative weights for this test."""
    return all(w.denominator == 1 for w in coordinates(central(k, r), targets(k, r)))


def residual(half, k, r):
    return [t-sum(w*d**(2*j) for d, w in half.items())
            for j, t in enumerate(targets(k, r))]


def design(k, r, step):
    """Return a positive row or None if the chosen repair cannot produce one."""
    small = central(k, r)
    wide = [k % 2 + step*j for j in range(r+1)]
    assert step > 0 and step % 2 == 0 and wide[-1] < k
    half = {d: comb(k, (k-d)//2) for d in range(k % 2, k+1, 2)}
    if 0 in half:
        half[0] //= 2
    for nodes in (wide, small):
        delta = list(coordinates(nodes, residual(half, k, r)))
        for d, u in zip(nodes, delta):
            half[d] += round(u)
    if min(half.values()) <= 0 or any(residual(half, k, r)):
        return None
    return [half[abs(k-2*i)]*(2 if k == 2*i else 1) for i in range(k+1)]


def run():
    for r, limit in [(2, 6), (3, 45), (4, 1500), (5, 3000)]:
        for k in range(2*r, limit+1):
            if not feasible_lattice(k, r):
                continue
            step = max(2, 2*round(isqrt(k)/2))
            step = min(step, 2*((k-1)//(2*r)))
            if not step:
                continue
            w = design(k, r, step)
            print('moment', 2*r, 'first passing k since', 2*r, 'is', k,
                  'step', step, 'positive row', bool(w))
            if w:
                assert w[0] == 1 and w == w[::-1] and sum(w) == 2**k
                assert all(sum(v*(k-2*i)**(2*j) for i, v in enumerate(w)) == 2*t
                           for j, t in enumerate(targets(k, r)))
            break
        else:
            print('no tested construction through', limit, 'for', 2*r)


if __name__ == '__main__':
    run()
