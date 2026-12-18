"""Independent binary check of the shared symmetric half-angle.

The input is the symmetric Cayley parameter of a genuine mirror turn.
The mirror library evaluates the turn by rational division in grid windows.
A second engine recovers the angle by the odd series in J² and evaluates
both exponentials in coefficient arithmetic.
"""
from argparse import ArgumentParser
from itertools import product as words
from math import factorial
from pathlib import Path
import sys
from time import monotonic

from balance import positions
from rows import angle_for_pair, row_turn
from .digits import (N, ZERO, ONE, MOD, AXIS_X, AXIS_Y, point, from_grid, add,
                     times, first, cut, griddigits, stripe)

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'mirror_circle'))
from mirror import Window, symmetric, unity, turn_from, exp_twice

J = add(AXIS_X, ONE, -1)
L = times(AXIS_X, AXIS_Y)
J2 = add(ONE, L, -1)
assert J2 == times(J, J)


def angle(tau):
    """Invert the positive mirror parameter via atanh(J*tau)/J at finite precision."""
    sq = times(J2, times(tau, tau))
    h = power = tau
    for n in range(3, N, 2):
        power = times(power, sq)
        if power == ZERO:
            break
        h = add(h, power, pow(n, -1, MOD))
    return h


def exponential(g):
    """Evaluate exp(2g) with integer numerator and odd denominator per coefficient."""
    total = power = ONE
    for n in range(1, N):
        power = times(power, g)
        if power == ZERO:
            break
        f = factorial(n)
        twos = (f & -f).bit_length()-1
        total = add(total, power, 2**(n-twos)*pow(f >> twos, -1, MOD))
    return total



def example():
    """Compare the 0110 button against the mirror and coordinate engines directly."""
    observed = positions(['0', '0', '1'], ['1'])['1']
    h = from_grid(angle_for_pair(row_turn(1, N+1), N))
    a, b = point(h)
    assert (cut(a, 8), cut(b, 8)) == tuple(cut(from_grid(p), 8) for p in observed)
    x, y = [Window(8, p) for p in observed]
    j = Window(8, {(1, 0): 1})-unity(8)
    trial = x+j*y
    actual = exp_twice(j*Window(8, griddigits(h)))
    assert cut(from_grid(actual.cells()), 8) == cut(exponential(times(J, h)), 8)
    assert (trial-actual).layer(6) == '0010100'
    assert (trial*trial.mirror()-unity(8)).layer(7) == '00111100'
    print('0110 packed', *(trial.layer(i) for i in range(8)))
    print('0110 clock ', *(actual.layer(i) for i in range(8)))


def test(depth):
    t = monotonic()
    j = Window(depth, {(1, 0): 1})-unity(depth)
    _, count = symmetric(depth, 1, depth-1, [])
    seen_mirror = set()
    seen_pair = set()
    defects = 0
    for index, bits in enumerate(words([0, 1], repeat=count)):
        tau, _ = symmetric(depth, 1, depth-1, bits)
        turn = turn_from(tau, j)
        u = from_grid(tau.cells())
        h = angle(u)
        assert first(h) == first(u)
        x = exponential(times(J, h))
        assert cut(x, depth) == cut(from_grid(turn.cells()), depth)
        if index < 4 or sum(bits) == 1:
            check = exp_twice(j * Window(depth, griddigits(h)))
            assert check.key() == turn.key()
        a, b = point(h)
        q = add(a, times(J, b))
        qstar = add(a, times(J, b), -1)
        wrong = add(q, x, -1)
        defect = add(ONE, times(q, qstar), -1)
        assert first(wrong) == min(N, 2+2*first(h))
        assert first(defect) == min(N, 3+2*first(h))
        if first(defect) < N:
            defects += 1
        seen_mirror.add(cut(x, depth))
        seen_pair.add((cut(a, depth), cut(b, depth)))
        if u == L:
            print('tau=XY. First discrepancies in A+JB and its mirror norm', stripe(wrong), stripe(defect))
        if (index+1) % 4096 == 0:
            print('Cases', index+1, 's', round(monotonic()-t, 2), flush=True)
    assert len(seen_mirror) == len(seen_pair) == 1 << count
    assert 2*len(seen_mirror) == 1 << (depth*depth//4)
    print('depth', depth, 'positive mirror turns', len(seen_mirror), 'symmetric principal pairs',
          len(seen_pair), 'defects within 16 layers', defects, 's', round(monotonic()-t, 2))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, default=5, choices=range(3, 9))
    depth = parser.parse_args().depth
    example()
    test(depth)
