"""Short, exact examples for the XY notes. Run from research/binary_circle."""

from argparse import ArgumentParser
from pathlib import Path

from balance import inverse, positions, rotate
from circle import add as combine_grids, multiply, sweep
from interior import label, locate, moments, readings
from rows import row_turn
from shape import diagonal, native_chord, squared_chord
from .digits import (N, ONE, ZERO, add, cells, cell_turns, cut, distance, first, from_grid,
                     inverse as undo, product, stripe, times)


def clock(rates, probe):
    """Extrapolate solely from the X edge. Test native distances and the printed examples."""
    names = [label(i, j) for i, j in cells(6)]
    tests = ['0', '2', '3', '5', 'X+XY', 'Y+XY', '1+X^2Y', 'X+2XY+X^2+Y^2',
             'Y+2XY+X^2+Y^2', 'XY+Y^2+X^3Y', 'XY+X^2+XY^3', 'X^2+XY']
    p = positions(rates, names+tests)
    row = [p[label(i, 0)] for i in range(6)]
    visible = 0
    for j in range(1, 6):
        row = [rotate(rotate(a, a), inverse(b)) for a, b in zip(row, row[1:])]
        for i, point in enumerate(row):
            assert point == p[label(i, j)]
            visible += point != p['0']

    def chord(time, base):
        value, tail = squared_chord(p[time], p[base], 8)
        assert all(sum(pos) >= 8 for pos in tail)
        if probe:
            assert native_chord(probe, p[time], p[base], 8) == value
        return value

    assert chord('X^2', 'X') == chord('XY', 'X')
    assert chord('Y^2', 'Y') == chord('XY', 'Y')
    assert chord('X+2XY+X^2+Y^2', '5') == chord('Y+2XY+X^2+Y^2', '5')
    if rates == ['1']:
        # The 011 reference has a special first-layer rule. A shift alone fails.
        p['anchor'] = row_turn(-1, 8)
        before = chord('0', 'anchor')
        for name, expected in [('X', '1101100'), ('Y', '0001010')]:
            changes = {pos: 1 for pos in set(chord(name, 'anchor')) ^ set(before)}
            assert min(map(sum, changes)) == 6 and diagonal(changes, 6) == expected
    if rates in (['1'], ['1', '-2', '3', '-1']):
        turns = cell_turns(6, len(rates) > 1)
        for turn, name in zip(turns, names):
            assert tuple(cut(a, 8) for a in turn) == tuple(cut(from_grid(a), 8) for a in p[name])
        reference = chord('0', '1')
        for name, mask in [('X^2', '11110000'), ('XY', '01111000'),
                           ('Y^2', '00111100'), ('X^2+XY', '10001000')]:
            value = chord(name, '1')
            changed = {pos: 1 for pos in set(value) ^ set(reference)}
            assert all(sum(pos) == 7 for pos in changed)
            assert diagonal(changed, 7) == mask
            print(name, 'before', diagonal(reference, 7), 'after', diagonal(value, 7), 'flips', mask)
        left, right = chord('X+XY', '2'), chord('Y+XY', '2')
        assert diagonal(left, 6) == '0010100' and diagonal(right, 6) == '1010000'
        bx = rotate(p['X'], inverse(p['1']))[1]
        bxy = rotate(p['XY'], inverse(p['1']))[1]
        prediction = sweep({k: 4*c for k, c in multiply(bx, bxy).items()}, 2, 2, 8)[0]
        assert prediction == sweep(combine_grids(left, right, -1), 2, 2, 8)[0]
        assert diagonal(left, 4) != diagonal(chord('1+X^2Y', '2'), 4)
        a, b = chord('XY+Y^2+X^3Y', '3'), chord('XY+X^2+XY^3', '3')
        assert min(sum(pos) for pos in set(a) ^ set(b)) == 7
    print('Matched 15 hidden point prefixes,', visible, 'distinct from home at depth 8. Rates', rates)


def indicators(mixed):
    """Check the first differing patterns at 63 cells for each of four initial times."""
    turns = cell_turns(11, mixed)
    home = (ONE, ZERO)
    for base in [home, turns[1], turns[2], turns[4]]:
        for k, (i, j) in enumerate(cells(11)):
            if i+j < 2:
                continue
            for anchor, shift, pattern in ((turns[0], 5, '1111'), ((ZERO, ONE), 3, '101')):
                diff = add(distance(product(base, turns[k]), anchor), distance(base, anchor), -1)
                assert stripe(diff) == (i+j+shift, '0'*j+pattern+'0'*(i+shift+1-len(pattern)))
    print('Matched 504 masks, mixed', mixed)


def identity(mixed):
    """Check the squared difference identity directly, including five different anchors."""
    turns = cell_turns(3, mixed)
    items = [(ONE, ZERO)]
    for turn in turns:
        items += [product(p, turn) for p in items]
    refs = [turns[0], tuple(map(from_grid, row_turn(-1, N))), (ZERO, ONE), undo(turns[1]),
            tuple(map(from_grid, row_turn(1, N)))]
    anchors = [(product(q, q), [distance(p, q) for p in items]) for q in refs]
    count = zeros = 0
    for i, a in enumerate(items):
        for j, b in enumerate(items[:i+1]):
            ab = product(a, b)
            d = distance(a, b)
            for q2, f in anchors:
                gap = add(f[i], f[j], -1)
                other = distance(ab, q2)
                squared = times(gap, gap)
                assert squared == times(d, other)
                zeros += squared == ZERO
                if max(first(d), first(other)) < N:
                    assert 2*first(gap) == first(d)+first(other)
                count += 1
    print('Checked', count, 'chord identities,', zeros, 'zero on both sides at depth', N, 'mixed', mixed)


def repeat(mixed):
    """Compose the base turns repeatedly and observe both distances to the ordinary clock."""
    one, x, y, _, xy, _ = cell_turns(3, mixed)
    plus, minus = product(x, xy), product(y, xy)
    twice = product(one, one)
    p = q = ref = (ONE, ZERO)
    hidden = 0
    for k in range(1, 2049):
        p, q, ref = product(p, plus), product(q, minus), product(ref, twice)
        gap = add(distance(p, ref), distance(q, ref), -1)
        twos = (k & -k).bit_length()-1
        assert first(gap) == min(6+2*twos, N)
        hidden += gap == ZERO
    print('Checked 2048 repetitions,', hidden, 'unresolved at depth', N, 'mixed', mixed)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--native', type=Path)
    args = parser.parse_args()
    for i, j in cells(32):
        linear, quadratic = readings(i, j)
        assert (moments(i, j)+(0, 0))[1:3] == (linear, quadratic)
        assert locate(linear, quadratic) == (i, j)
    for rate in (['1'], ['1', '-2', '3', '-1'], ['Y', '0', '-1'], ['0', '1']):
        clock(rate, args.native.resolve() if args.native else None)
    for mixed in (False, True):
        indicators(mixed)
        identity(mixed)
        repeat(mixed)
