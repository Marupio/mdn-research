"""Recover withheld time words from selected digits of measured squared chords.

Choose north and the deep-time restriction together, or the 011 anchor
with the finite-resolution count check for a reference on the walk.
"""

from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from time import monotonic

from interior import encode
from rows import row_turn
from shape import squared_chord
from velocity import combine
from .digits import N, ONE, ZERO, cell_turns, distance, from_grid, griddigits, product
from .screen import points


def start(d):
    return d*(d+1)//2


def sizes(m, depth):
    """Count readouts at the rate-matched reference by number of compatible input words."""
    half = (m+1)//2
    assert depth >= max(half, m-1)
    total = start(depth)
    counts = Counter({1 << (total-start(half)): 1})
    for h in range(half):
        length = max(half, m-h-1)
        branches = 2 if length > h+1 else 1
        available = (1 << (start(length)-start(h))) - (1 << (start(length)-start(h+1)))
        counts[branches << (total-start(length))] += available//branches
    assert sum(size*n for size, n in counts.items()) == 1 << total
    return counts


def observe(chord, depth, anchor):
    """Read one bit per unknown time bit, packing them in X-first order."""
    if anchor == '011':
        code = int((4, 0) in chord)
        for i, j in chord:
            d = i+j-5
            if 1 <= d < depth and 1 <= i <= d+1:
                code |= 1 << (start(d)+d+1-i)
        return code
    shift = 3 if anchor == 'north' else 5
    code = 0
    for i, j in chord:
        d = i+j-shift
        if j <= d < depth and (shift == 3 or d >= 2):
            code |= 1 << (start(d)+j)
    return code


def recover(code, depth, anchor, estimate):
    """Predict with earlier digits only, then cancel a shifted first-change pattern."""
    if anchor == '011':
        t = code & 1
        matches = [j for j in range(t, 8, 2) if estimate(j, anchor) & 7 == code & 7]
        assert len(matches) == 1
        prefix = matches[0]
        for d in range(2, depth):
            residual = (code ^ estimate(prefix, anchor)) >> start(d)
            for j in range(d, -1, -1):
                if residual & (1 << j):
                    prefix |= 1 << (start(d)+j)
                    for k in ((0, 4) if t else (0, 1, 2, 3)):
                        if j >= k:
                            residual ^= 1 << (j-k)
        return prefix

    stencil = 0b101 if anchor == 'north' else 0b1111
    prefix = 0
    for d in range(0 if anchor == 'north' else 2, depth):
        residual = (code ^ estimate(prefix, anchor)) >> start(d)
        for j in range(d+1):
            if residual & (1 << j):
                residual ^= stencil << j
                prefix |= 1 << (start(d)+j)
    return prefix


def predictor(depth, mixed):
    """Build prefix predictions with coefficient arithmetic. No observations enter this cache."""
    turns = cell_turns(depth, mixed)
    fixed = {'north': (ZERO, ONE), 'deep': turns[0], '011': tuple(map(from_grid, row_turn(-1, N)))}
    tab = [(ONE, ZERO)]
    for i in range(start(depth-1)):
        step = turns[i]
        tab.extend(product(tab[mask], step) for mask in range(1 << i))

    @lru_cache(maxsize=None)
    def estimate(prefix, anchor):
        assert prefix < len(tab)
        measured = distance(tab[prefix], fixed[anchor])
        return observe(griddigits(measured), depth, anchor)

    return estimate


def raw(pair, fixed, layers):
    """Measure by direct differences and squaring with a retained remainder."""
    value, tail = squared_chord(pair, fixed, layers)
    assert all(sum(pos) >= layers for pos in tail)
    return value


def test(depth, mixed, swapped):
    t = monotonic()
    total = 1 << start(depth)
    estimate = predictor(depth, mixed)
    same = combine([row_turn(j, 8) for j in (0, -1, 1, 2)],
                   [1, -2, 3, -1] if mixed else [1, 0, 0, 0], 8)
    refs = {'011': row_turn(-1, 8)} if swapped else {'north': ({}, {(0, 0): 1}), 'deep': same}
    done = {name: bytearray(total >> 3 if name == 'deep' else total) for name in refs}
    hist = Counter()
    for mask, pair in points(depth, mixed):
        if swapped:
            hist[encode(raw(pair, same, depth+5))] += 1
        for name, ref in refs.items():
            if name == 'deep' and mask & 7:
                continue
            chord = raw(pair, ref, depth+(3 if name == 'north' else 5))
            code = observe(chord, depth, name)
            answer = recover(code, depth, name, estimate)
            assert answer == mask, (mask, name, code, answer)
            key = code >> (3 if name == 'deep' else 0)
            assert not done[name][key]
            done[name][key] = 1
        if (mask+1) % 131072 == 0:
            print('Decoded', mask+1, 'elapsed', round(monotonic()-t, 2), flush=True)
    for name, seen in done.items():
        assert all(seen)
        print(name, 'all possible readings validated', len(seen))
    if swapped:
        for n in range(depth+5, 4, -1):
            actual = Counter(hist.values())
            assert actual == sizes(n-4, depth)
            print('Rate-matched anchor, layers', n, 'different words', len(hist), 'sizes', actual)
            short = Counter()
            limit = (1 << start(n-1))-1
            for key, value in hist.items():
                short[key & limit] += value
            hist = short


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, choices=range(3, 7), default=3)
    parser.add_argument('--mixed', action='store_true')
    parser.add_argument('--swapped', action='store_true', help='Probe with 011 and count on-walk ties')
    args = parser.parse_args()
    test(args.depth, args.mixed, args.swapped)
