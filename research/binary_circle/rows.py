"""Axis readings, row turns and distance coordinates in binary forward windows."""

from itertools import product
from pathlib import Path
import sys

from circle import add, cut, divide_layer, layer, multiply, reciprocal, square, sweep
from motion import HOME, all_dots, compose
from shape import diagonal, native_chord, point, squared_chord, turn_left, view


def row_turn(j, n):
    """Turn with B=2XY^j for j>=0. Use j=-1 for B=2Y."""
    if j == -1:
        return point(['011'], n)
    return point(['0'*(i+1) for i in range(2, j+2)] + ['0'*j+'110'], n)


def row(g, j, n):
    """Unsigned binary reading of Y row j, with X exponent zero first."""
    return sum(g.get((i, j), 0) << i for i in range(n-j))


def edges(p, n):
    """Read the bottom row and left column of the second grid."""
    b = p[1]
    return row(b, 0, n), row({(j, i): c for (i, j), c in b.items()}, 0, n)


def principal_panel(n):
    """Generate the independent address counts and the corresponding coordinate pair."""
    order = [0, -1, *range(1, n-2)]
    turns = [row_turn(j, n) for j in order]
    periods = [1 << (n-2-max(0, j)) for j in order]
    powers = []
    for turn, period in zip(turns, periods):
        table = [HOME]
        for _ in range(period):
            p, tails = compose(table[-1], turn, n)
            assert all(sum(k) >= n for t in tails for k in t)
            table.append(p)
        assert table[-1] == HOME
        powers.append(table[:-1])
    for indices in product(*(range(k) for k in periods)):
        p = HOME
        for i, table in zip(indices, powers):
            if i:
                p, _ = compose(p, table[i], n)
        yield indices, p


def check_rows(n):
    """Enumerate addresses, compare the whole circle, and test the row increment law."""
    seen, by_edges, literal = set(), {}, set()
    turns = {j: row_turn(j, n) for j in range(1, n-2)}
    for address, p in principal_panel(n):
        a, b = p
        assert by_edges.setdefault(edges(p, n), address[:2]) == address[:2]
        for j, button in turns.items():
            after, _ = compose(p, button, n)
            assert edges(p, n) == edges(after, n)
            assert all(row(b, h, n) == row(after[1], h, n) for h in range(j))
            assert (row(after[1], j, n)-row(b, j, n)-4*row(a, 0, n)) % (1 << (n-j)) == 0
        for _ in range(4):
            assert view(p, n) not in seen
            seen.add(view(p, n))
            if all(y == 0 for x, y in p[0]) and all(x == 0 for x, y in p[1]):
                literal.add(view(p, n))
            p = turn_left(p, n)
    assert literal == {view(HOME, n), view(turn_left(HOME, n), n)}
    assert len(by_edges) == 1 << (2*(n-2))
    assert seen == {view(p, n) for p in all_dots(n)}
    print(f'Depth {n}: {len(seen)} distinct addresses, {len(by_edges)} principal edge pairs, two axis-supported dots.')


def angle_for_pair(p, n):
    """Compute the half-angle h by arctan, using n+1 layers of a principal point."""
    one = HOME[0]
    # Recover U and T from A-1=2U and B=2T by triangular division.
    u, t = {}, {}
    for source, out in ((add(p[0], one, -1), u), (p[1], t)):
        for k in range(n):
            remainder, _ = sweep(add(source, out, -2), 2, 2, k+2)
            assert not cut(remainder, k+1)
            out.update(divide_layer(layer(remainder, k+1), 2))
    inv, _ = reciprocal(add(one, u), 2, 2, n)
    z, _ = sweep(multiply(t, inv), 2, 2, n)
    z2 = square(z)
    total = {}
    for k in range(1, n, 2):
        total = add(total, z, (-1)**(k//2)*pow(k, -1, 2**n))
        z, _ = sweep(multiply(z, z2), 2, 2, n)
    return sweep(total, 2, 2, n)[0]


def distance_pair(p, n):
    """Two true squared chords, each with n layers, to the two compass references."""
    east = squared_chord(p, HOME, n)[0]
    north = squared_chord(p, turn_left(HOME, n), n)[0]
    return east, north


def check_distances(n, executable):
    """Check the scale, recovered addresses and all digit-level memberships."""
    four = {(0, 0): 4}
    answers = set()
    for p in all_dots(n):
        d = distance_pair(p, n+1)
        for g, distance in zip(p, d):
            assert distance == sweep(add({(0, 0): 2}, g, -2), 2, 2, n+1)[0]
        x, y = (add(g, {(0, 0): 2}, -1) for g in d)
        inside, tail = sweep(add(add(square(x), square(y)), four, -1), 2, 2, n+1)
        assert not inside and all(sum(k) > n for k in tail)
        answers.add(view(d, n+1))
    assert len(answers) == len(all_dots(n))
    if executable:
        p = HOME
        turn = row_turn(0, n+1)
        for _ in range(2**(n-2)):
            pair = distance_pair(p, n+1)
            for g, ref in zip(pair, (HOME, turn_left(HOME, n+1))):
                assert native_chord(executable, p, ref, n+1) == g
            p, _ = compose(p, turn, n+1)
    print(f'{len(answers)} distance pairs at depth {n+1}, including both native chords along 110: {bool(executable)}.')


def check_angle():
    """Test the angle of 110, the two edge readings and interior examples."""
    n = 9
    buttons = [row_turn(j, n) for j in (0, -1, 1, 2)]
    angles = [angle_for_pair(p, n-1) for p in buttons]
    print('110 half-angle:', ' '.join(diagonal(angles[0], j) for j in range(n-1)))
    p, h = HOME, {}
    for i in range(24):
        j = (i*i+i//3) % len(buttons)
        p, _ = compose(p, buttons[j], n)
        h, _ = sweep(add(h, angles[j]), 2, 2, n-1)
        assert h == angle_for_pair(p, n-1)
    for j in (0, 1):
        p, observed = HOME, set()
        for i in range(1 << (n-2)):
            values = edges(p, n)
            assert values[1-j] == 0
            observed.add(values[j])
            p, _ = compose(p, buttons[j], n)
        assert observed == set(range(0, 1 << n, 4)) and p == HOME
    print('24 mixed angle additions and both complete nine-layer edge cycles matched.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    probe = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
    for depth in (3, 4, 5):
        check_rows(depth)
        check_distances(depth, probe)
    check_angle()
