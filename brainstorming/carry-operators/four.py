"""Find all four-counter carries with the four heat scores zero through layer 28."""

from collections import defaultdict
from itertools import combinations_with_replacement

from experiment import sweep, check_trace


def scores(cell):
    """Return the first four backward heat scores for one destination (x,y)."""
    x, y = cell
    d, t = x-y, x+y
    return (d, d*d-t, d**3-3*d*t, d**4-6*d*d*t+3*t*t)


def four_counters(limit):
    """Meet two pairs of destinations on opposite scores, allowing repetitions."""
    cells = [(i, n-i) for n in range(1, limit+1) for i in range(n+1)]
    pairs = defaultdict(list)
    for u, v in combinations_with_replacement(cells, 2):
        key = tuple(a+b for a, b in zip(scores(u), scores(v)))
        pairs[key].append((u, v))
    results = set()
    for key, left in pairs.items():
        right = pairs.get(tuple(-x for x in key), ())
        for a in left:
            for b in right:
                results.add(tuple(sorted(a+b)))
    return results


def run():
    results = four_counters(28)
    print('All four-counter solutions through layer 28:', sorted(results))
    assert results == {((5, 11), (6, 6), (11, 5), (14, 14))}
    stencil = dict.fromkeys(next(iter(results)), 1)
    for p in stencil:
        print(p, 'scores', scores(p))
    for raw in [{(0, 0): 4}, {(0, 0): 16}, {(0, 0): 1024},
                {(0, 0): -5, (5, 11): 5, (2, 3): 73, (1, 160): 19}]:
        for depth in (1, 12, 13, 17, 28, 29, 66, 150):
            check_trace(raw, 4, stencil, depth, 5)
        if (0, 0) in raw and raw[0, 0] > 0:
            digits, rest, trace = sweep(raw, 4, stencil, 421)
            assert not rest and sum(digits.values()) == raw[0, 0]
            print('input', raw[0, 0], 'settled cells', len(digits),
                  'last occupied layer', max(map(sum, digits)), 'moves', sum(trace.values()))
    print('32 exact boundary and score checks passed')


if __name__ == '__main__':
    run()
