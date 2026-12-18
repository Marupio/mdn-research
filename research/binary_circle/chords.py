"""Check the 110 cycles and squared chords for both compass starts."""

from pathlib import Path
import sys

from circle import add, cut, divide_layer, layer, sweep
from motion import HOME, all_dots, compose, panel
from shape import diagonal, native_chord, squared_chord, turn_left, view


def recover(distance, depth):
    """Recover one coordinate prefix from 2 minus its squared chord to an axis point."""
    twice, _ = sweep(add({(0, 0): 2}, distance, -1), 2, 2, depth+1)
    answer = {}
    for j in range(depth):
        # At its first unsettled layer doubling sends a bit to both neighbours.
        residual, _ = sweep(add(twice, answer, -2), 2, 2, j+2)
        assert not cut(residual, j+1)
        bits = divide_layer(layer(residual, j+1), 2)
        assert bits is not None
        answer.update(bits)
    return answer


def cycles(n):
    """Partition the full set of legal dots by actually applying the turn."""
    turn = list(panel(max(3, n)))[1]
    dots = {view(p, n): p for p in all_dots(n)}
    unseen = set(dots)
    routes = []
    while unseen:
        start = key = next(iter(unseen))
        walk = []
        while key in unseen:
            unseen.remove(key)
            walk.append(key)
            p, tails = compose(dots[key], turn, n)
            assert all(sum(pos) >= n for tail in tails for pos in tail)
            key = view(p, n)
        assert key == start
        routes.append(walk)
    assert all(len(row) == 2**(n-2) for row in routes)
    east = next(w for w in routes if view(HOME, n) in w)
    north = next(w for w in routes if view(turn_left(HOME, n), n) in w)
    assert not set(east).intersection(north)
    assert {view(turn_left(dots[k], n), n) for k in east} == set(north)
    print(f'{n} layers, {len(dots)} dots, {len(routes)} disjoint cycles of {len(east)}.')


def coordinates():
    """Use both measured chords on lifts one layer deeper than the requested view."""
    north = turn_left(HOME, 5)
    seen = set()
    for p in all_dots(5):
        for g, start in zip(p, (HOME, north)):
            distance, tail = squared_chord(p, start, 5)
            assert all(sum(pos) >= 5 for pos in tail)
            assert recover(distance, 4) == cut(g, 4)
        seen.add(view(p, 4))
    assert len(seen) == 128
    print('Recovered all 128 four-layer dots from five-layer chords on all 2,048 lifts.')


def two_starts(executable):
    """Compare the starts, signed steps and a directional swap with integer sweeps."""
    n = 9
    north, turn = list(panel(n))[:2]
    p, q = HOME, north
    distances = []
    for i in range(9):
        assert q == turn_left(p, n)
        d, _ = squared_chord(p, HOME, n)
        assert d == squared_chord(q, north, n)[0]
        if executable:
            assert d == native_chord(executable, p, HOME, n)
            assert d == native_chord(executable, q, north, n)
        print(i, *(diagonal(d, r) for r in range(4, n)))
        distances.append(d)
        if i == 3:
            back = turn[0], sweep(add({}, turn[1], -1), 2, 2, n)[0]
            assert view(back, 4) == view(p, 4)
            assert squared_chord(back, HOME, n)[0] == distances[1]
        p, _ = compose(p, turn, n)
        q, _ = compose(q, turn, n)
    assert cut(distances[1], 7) == cut(distances[3], 7)
    assert cut(distances[1], 8) != cut(distances[3], 8)
    assert not cut(distances[4], 8) and diagonal(distances[4], 8) == '101010100'
    swap = tuple({(y, x): v for (x, y), v in g.items()} for g in turn)
    assert diagonal(squared_chord(swap, HOME, n)[0], 4) == '00101'
    if executable:
        print('18 native squared chords matched through nine layers.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    for depth in range(2, 6):
        cycles(depth)
    coordinates()
    two_starts(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None)
