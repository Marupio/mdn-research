"""Independent integer pile check. Run with python3 check.py."""

from collections import Counter


def settle(pile, last):
    """Project signed raw piles onto layers 0 through last, dropping the outgoing rim."""
    bits = set()
    for n in range(last + 1):
        for x in range(n + 1):
            y = n - x
            pairs, bit = divmod(pile[x, y], 2)
            if bit:
                bits.add((x, y))
            pile[x + 1, y] += pairs
            pile[x, y + 1] += pairs
    return bits


def double(bits, m, last):
    """Two copies and ordered cross-pairs. None means no delayed term."""
    pile = Counter()
    for x, y in bits:
        pile[x, y] += 2
        for u, v in bits:
            pile[x + u, y + v] += 2
            if m is not None:
                pile[x + u + m, y + v + m] += 1
    return settle(pile, last)


def check_kernel():
    last = 4
    sites = [(x, n-x) for n in range(last + 1) for x in range(n+1)]
    for m in (None, 1, 2, 3):
        count = 0
        for word in range(1 << len(sites)):
            bits = {p for i, p in enumerate(sites) if word & (1 << i)}
            if not double(bits, m, last):
                count += 1
        print(f'Layer 4 inclusive, m={m}, self-cancelling grids {count}')
        assert count == (32 if m in (1, 2) else 64)


def check_basis(m, last):
    generators = [settle(Counter({(0, 0): -1}), last), {(0, 1)}]
    generators.extend({(i, 0)} for i in range(1, last + 1) if i != 2*m)
    pivots = {}
    for bits in generators:
        while bits:
            layer = min(map(sum, bits))
            row = sum(1 << x for x, y in bits if x + y == layer)
            while (layer, row.bit_length()) in pivots:
                row ^= pivots[layer, row.bit_length()]
            assert row
            pivots[layer, row.bit_length()] = row
            bits = double(bits, m, last)
    assert len(pivots) == (last+1)*(last+2)//2
    print(f'Layer {last} inclusive, m={m}, independent leading rows {len(pivots)}')


if __name__ == '__main__':
    check_kernel()
    for delay in range(1, 8):
        check_basis(delay, 12)
