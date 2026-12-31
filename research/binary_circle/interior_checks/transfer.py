"""Predict sixteen layers at Y times 110 minus 0110 from just eight layers at 110.

Use the direct measurements from interior_checks.screen. At MDN_AUDIT_LAYERS=24
also locate every mirror split at the new rate independently, through layer 23.
"""

from argparse import ArgumentParser
from array import array
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
from time import monotonic

from rows import angle_for_pair, row_turn
from .audit import reflection, screen_poly, tables
from .digits import (N, MOD, AXIS_Y, ONE, ZERO, add, cells, cut, distance, first, from_grid,
                     point, product, reciprocal, scaled, speed, times)
from interior import first_split


def rates():
    """Calibrate lambda from the two button clocks alone. Cancel X in coefficient form."""
    original = speed(False)
    middle = from_grid(angle_for_pair(row_turn(1, N+1), N))
    late = add(times(AXIS_Y, original), middle, -1)
    assert original[0] == late[0] == 0
    ratio = times(late[1:]+(0,), reciprocal(original[1:]+(0,)))
    assert first(late) == 5 and first(ratio) == 4 and times(ratio, original) == late
    return late, times(ratio, ratio)


def predictor(ratio2):
    """The code is the original eight-layer squared chord, packed by rows."""
    @lru_cache(maxsize=1024)
    def predict(code):
        d = screen_poly(code)
        assert all(v % 4 == 0 for v in d)
        u = tuple(v//4 for v in d) + (0,)*(N-len(d))
        correction = scaled(times(u, u), pow(3, -1, MOD))
        naive = scaled(times(ratio2, u), 4)
        fixed = add(naive, scaled(times(ratio2, correction), 4))
        return cut(fixed, 16), cut(naive, 16)

    return predict


def test(depth, data):
    start = monotonic()
    sites = cells(depth)
    n = len(sites)
    count = 1 << n
    words = array('Q')
    with data.open('rb') as stream:
        words.fromfile(stream, count)
        assert not stream.read(1)
    if sys.byteorder == 'big':
        words.byteswap()
    rate, ratio2 = rates()
    predict = predictor(ratio2)
    turns = [point(times(rate, from_grid({site: 1}))) for site in sites]
    refs = [(ONE, ZERO)]
    for _ in sites:
        refs.append(product(refs[-1], turns[0]))
    half = n//2
    left = tables(turns[:half], sites[:half], depth)
    right = tables(turns[half:], sites[half:], depth)
    rev1 = reflection(sites[:half], sites)
    rev2 = reflection(sites[half:], sites)
    low = (1 << half)-1
    corrections = checked = 0
    report = 131072
    hist = Counter()
    for i, (p, k, e, o) in enumerate(right):
        for j, (q, l, f, g) in enumerate(left):
            mask = i << half | j
            rev = rev2[i] | rev1[j]
            if mask > rev:
                continue
            ref = refs[k+l]
            direct = distance(product(p, q), ref)
            other = distance(product(right[rev >> half][0], left[rev & low][0]), ref)
            for index, measured in ((mask, direct), (rev, other)):
                full, naive = predict(words[index])
                assert full == cut(measured, 16), (index, full, measured)
                need = full != naive
                assert need == bool((index >> 1).bit_count() % 2)
                corrections += need
                checked += 1
                if mask == rev:
                    break
            a = tuple(x+y for x, y in zip(e, f))
            b = tuple(x+y for x, y in zip(o, g))
            guess = first_split(a, b, 5)
            actual = first(add(direct, other, -1))
            assert actual == (N if guess is None else min(guess, N))
            hist[actual if actual < N else 'equal through cutoff'] += 1 if mask == rev else 2
            if checked >= report:
                print('Checked', checked, 'of', count, 'elapsed', round(monotonic()-start, 2), flush=True)
                report += 131072
    assert checked == count and corrections == count//2
    print('Predicted through layer 15 for', checked, 'measurements. Quadratic terms needed', corrections)
    print('Mirror splits through layer', N-1, dict(hist))
    print('Old readings', predict.cache_info())
    if depth == 6 and N == 24:
        assert hist[23] == 88 and hist['equal through cutoff'] == 6108


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, choices=range(2, 7), default=3)
    parser.add_argument('data', type=Path)
    args = parser.parse_args()
    test(args.depth, args.data)
