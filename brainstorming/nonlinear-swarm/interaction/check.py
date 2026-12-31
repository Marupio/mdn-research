"""Check coincidence bonuses on settled binary grids with ordinary outgoing carries."""
from collections import Counter
from itertools import product
import subprocess
import sys

O, X, Y, XX, XY, YY = cells = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def settle(raw, last=None):
    """Fire one ordinary pair per step. Return visible digits and untouched remainder."""
    counts = Counter(raw)
    pending = [p for p in counts if counts[p] >= 2]
    while pending:
        p = x, y = pending.pop()
        if last is not None and x + y > last:
            continue
        counts[p] -= 2
        if counts[p] >= 2:
            pending.append(p)
        for q in ((x + 1, y), (x, y + 1)):
            counts[q] += 1
            if counts[q] == 2:
                pending.append(q)
    digits = frozenset(p for p in +counts if last is None or sum(p) <= last)
    return digits, Counter({p: counts[p] for p in +counts if p not in digits})


def diagonal(a, b, native):
    """Inspect input bits once, then compare the full finite ordinary settlement."""
    raw = Counter(a) + Counter(b)
    raw.update((x + 1, y + 1) for x, y in a & b)
    digits, tail = settle(raw)
    assert not tail
    prefix, rest = settle(raw, 2)
    assert settle(Counter(prefix) + rest)[0] == digits
    if native:
        request = ''.join(f'{x} {y} {n}\n' for (x, y), n in raw.items())
        reply = subprocess.check_output([native], input=request, text=True)
        actual = {}
        for line in reply.splitlines():
            x, y, n = map(int, line.split())
            actual[x, y] = n
        assert actual == Counter(digits)
    return digits, rest


def example(native):
    """Check the witness, including the carry across the last shared visible layer."""
    one, east = {O}, {X}
    d, _ = diagonal(one, one, native)
    left, left_rest = diagonal(d, east, native)
    s, _ = diagonal(one, east, native)
    right, right_rest = diagonal(one, s, native)
    assert d == {X, Y, XY} and s == {O, X}
    assert left == {Y, XX, (1, 2), (3, 1), (2, 2)}
    assert right == {Y, XX, (1, 2), (2, 1)}
    assert left_rest == Counter({(2, 1): 2, (1, 2): 1})
    assert right_rest == Counter({(2, 1): 1, (1, 2): 1})
    print("Full witness and remainders pass.", "Native checks: 4" if native else "")


def subsets(items):
    """All binary input grids or packets over the listed positions."""
    return [tuple(p for i, p in enumerate(items) if mask >> i & 1)
            for mask in range(1 << len(items))]


def exhaustive():
    """Construct 128 binary operation tables and directly test all bracketings."""
    states = subsets(cells)
    index = {frozenset(s): i for i, s in enumerate(states)}
    # Cache settlements by unordered input and packet. More than one packet
    # can hit XY, so tuples retain duplicate emissions.
    from functools import lru_cache

    @lru_cache(None)
    def apply(i, j, bonus):
        return index[settle(states[i] + states[j] + bonus, 2)[0]]

    passed = 0
    for origin, east, north in product(subsets((X, Y, XY)), subsets((XX, XY)), subsets((XY, YY))):
        packets = (origin, east, north)
        extra = [sum((pkt for bit, pkt in enumerate(packets) if m >> bit & 1), ())
                 for m in range(8)]
        table = [[apply(i, j, extra[i & j & 7]) for j in range(64)] for i in range(64)]
        active = sum(1 << k for k, p in enumerate(packets) if p)
        predicted = all(not (active & table[1 << k][1 << k]) for k in range(6))
        violations = sum(table[ij][k] != row[jk]
                         for row in table for j, ij in enumerate(row)
                         for k, jk in enumerate(table[j]))
        assert predicted == (violations == 0)
        passed += not violations
    assert passed == 50
    print(f"{passed}/128 associative. All predictions matched over {128*64**3:,} triples.")


if __name__ == '__main__':
    example(sys.argv[1] if len(sys.argv) > 1 else None)
    exhaustive()
