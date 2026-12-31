"""Jump divisibility and a Gaussian proposal repaired using exact arithmetic."""

from decimal import Decimal, localcontext
from math import lcm
from design import central, coordinates, residual


def jump_multiple(order):
    """Least common multiple of all positive odd pair products within the budget."""
    assert order >= 2 and order % 2 == 0
    result = 1
    for a in range(1, order, 2):
        for b in range(a, order-a+1, 2):
            result = lcm(result, a*b)
    return result


def sample(k):
    """Sample a Gaussian, normalized on the finite row. Return integer half-counts."""
    with localcontext() as ctx:
        ctx.prec = k//3+30
        offsets = range(k % 2, k+1, 2)
        half = {d: (Decimal(-d*d)/(2*k)).exp() for d in offsets}
        if not k % 2:
            half[0] /= 2
        scale = Decimal(2**(k-1))/sum(half.values())
        counts = {d: max(1, round(x*scale)) for d, x in half.items()}
        counts[k] = 1
        return counts


def repair(k, r):
    """Correct the central r+1 half-counts. Check a full finite witness."""
    half = sample(k)
    nodes = central(k, r)
    changes = list(coordinates(nodes, residual(half, k, r)))
    for d, value in zip(nodes, changes):
        assert value.denominator == 1
        half[d] += int(value)
    assert min(half.values()) >= 1 and half[k] == 1
    assert not any(residual(half, k, r))
    return [half[abs(k-2*i)]*(2 if 2*i == k else 1) for i in range(k+1)]


def run():
    for m in range(4, 31, 2):
        print('through power', m, 'jump multiple', jump_multiple(m))
    for k, r in [(315, 4), (630, 4), (1575, 5)]:
        row = repair(k, r)
        assert row == row[::-1] and sum(row) == 2**k
        print('Gaussian repair', k, 'positive cells', len(row), 'through power', 2*r)


if __name__ == '__main__':
    run()
