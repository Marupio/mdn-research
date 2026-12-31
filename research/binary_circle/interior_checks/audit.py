"""Compare the predicted and measured first split for every finite binary word.

Two half-size tables avoid reconstructing each point one cell at a time.
An optional stream of direct eight-layer measurements gives a separate cross-check.
"""

from argparse import ArgumentParser
from array import array
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
from time import monotonic

from interior import first_split, split
from .digits import N, ONE, ZERO, add, cell_turns, cells, cut, distance, first, from_grid, product


def tables(turns, sites, depth):
    """Precompose a subset of the time cells. Track angle-free E and O separately."""
    size = (depth+1)//2
    out = [((ONE, ZERO), 0, (0,)*size, (0,)*size)]
    for step, (x, y) in zip(turns, sites):
        u, v = split(x, y)
        u += (0,)*(size-len(u))
        v += (0,)*(size-len(v))
        for point, age, even, odd in out[:]:
            e = tuple(a+b for a, b in zip(even, u))
            o = tuple(a+b for a, b in zip(odd, v))
            out.append((product(point, step), age+1, e, o))
    return out


def reflection(sites, all_sites):
    """Precompute the bit permutation that transposes a time prefix."""
    table = [0]
    for i, j in sites:
        mask = 1 << all_sites.index((j, i))
        table += [b | mask for b in table]
    return table


@lru_cache(maxsize=2048)
def screen_poly(code):
    """Translate the directly measured eight-layer chord into coefficient form."""
    return cut(from_grid({pos: 1 for i, pos in enumerate(cells(8)) if code >> i & 1}), 8)


def census(depth, mixed, screen):
    start = monotonic()
    sites = cells(depth)
    n = len(sites)
    size = 1 << n
    saved = None
    if screen:
        saved = array('Q')
        with screen.open('rb') as f:
            saved.fromfile(f, size)
            assert not f.read(1)
        if sys.byteorder == 'big':
            saved.byteswap()
    half = n//2
    low = (1 << half)-1
    turns = cell_turns(depth, mixed)
    ordinary = [(ONE, ZERO)]
    for _ in range(n):
        ordinary.append(product(ordinary[-1], turns[0]))
    left = tables(turns[:half], sites[:half], depth)
    right = tables(turns[half:], sites[half:], depth)
    rev1 = reflection(sites[:half], sites)
    rev2 = reflection(sites[half:], sites)
    hist = Counter()
    seen, report = 0, 131072
    for hi, (p, k, e, o) in enumerate(right):
        for lo, (q, l, f, g) in enumerate(left):
            mask = hi << half | lo
            refl = rev2[hi] | rev1[lo]
            if mask > refl:
                continue
            ref = ordinary[k+l]
            d1 = distance(product(p, q), ref)
            mirrored_hi = right[refl >> half][0]
            mirrored_lo = left[refl & low][0]
            d2 = distance(product(mirrored_hi, mirrored_lo), ref)
            if saved is not None:
                assert cut(d1, 8) == screen_poly(saved[mask]), mask
                assert cut(d2, 8) == screen_poly(saved[refl]), refl
            a = tuple(x+y for x, y in zip(e, f))
            b = tuple(x+y for x, y in zip(o, g))
            guess = first_split(a, b)
            actual = first(add(d1, d2, -1))
            if guess is None:
                label = 'same point' if not any(b) else 'opposite offsets'
                assert (mask == refl) == (label == 'same point')
                assert actual == N
            else:
                assert actual == guess, (mask, actual, guess, a, b)
                label = str(actual)
            mult = 1 if mask == refl else 2
            hist[label] += mult
            seen += mult
            if seen >= report:
                print('Checked', seen, 'of', size, 'elapsed', round(monotonic()-start, 2), flush=True)
                report += 131072
    print('First differences at', N, 'layers', dict(sorted(hist.items())))
    print('Total', seen, 'mixed', mixed, 'direct data compared', bool(screen))
    if depth == 6:
        assert hist == {'6': 524288, '7': 524288, '8': 528128, '9': 294876, '10': 148248,
                        '11': 50424, '12': 15960, '13': 3968, '14': 776, '15': 88,
                        'same point': 4096, 'opposite offsets': 2012}
    assert seen == size


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, choices=range(2, 7), default=3)
    parser.add_argument('--mixed', action='store_true')
    parser.add_argument('--screen', type=Path)
    args = parser.parse_args()
    census(args.depth, args.mixed, args.screen)
