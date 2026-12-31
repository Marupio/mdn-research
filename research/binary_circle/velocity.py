"""Check the velocity experiment against binary carry, arctan and direct rotations."""

import json
from pathlib import Path
import subprocess
import sys

from circle import add, complete, cut, multiply, reciprocal, sweep
from motion import HOME, compose
from rows import angle_for_pair, row_turn
from shape import diagonal, native_chord, squared_chord, view


# Signed, unswept multiplier grids. The browser parses the input column independently.
ONE = HOME[0]
X = {(1, 0): 1}
Y = {(0, 1): 1}
XY = {(1, 1): 1}
CASES = [
    (['1', '-2', '3', '-1'], [ONE, {(0, 0): -2}, {(0, 0): 3}, {(0, 0): -1}]),
    (['1'], [ONE]),
    (['Y'], [Y]),
    (['0', '0', '1'], [{}, {}, ONE]),
    (['Y', '0', '-1'], [Y, {}, {(0, 0): -1}]),
    (['X+Y'], [add(X, Y)]),
    (['0'], [{}]),
    (['1-X', 'XY', '2X-1', '-2', '1', '-3', '2'],
     [add(ONE, X, -1), XY, {(0, 0): -1, (1, 0): 2},
      {(0, 0): -2}, ONE, {(0, 0): -3}, {(0, 0): 2}]),
    (['Y^2', 'X', '-X-1', 'Y', '-3Y^2'], [
        {(0, 2): 1}, X, {(1, 0): -1, (0, 0): -1}, Y, {(0, 2): -3}]),
    (['Y+2X^2Y', '0', '-1'], [{(0, 1): 1, (2, 1): 2}, {}, {(0, 0): -1}]),
    (['1+3Y-Y^2+6X^2Y-2X^2Y^2', '-2'], [
        {(0, 0): 1, (0, 1): 3, (0, 2): -1, (2, 1): 6, (2, 2): -2}, {(0, 0): -2}]),
]


def observations(inputs):
    """Read the JS coordinates and the decoded integer rates at each resolution."""
    script = """
    const v = require('./velocity.js')
    const walks = JSON.parse(process.argv[1]).map(rates=>{
      const w = v.makeWalk(rates,8)
      const scans = [4,5,6,7,8].map(n=>{
        const j = v.makeWalk(rates,n)
        const slots = Array.from({length:64},(_,i)=>j.coordinates(i,'grids').join(','))
        return [n,j.period,j.speeds,new Set(slots).size]
      })
      return [v.layers(w.omega,7),w.samples.map(p=>[v.layers(p.a,8),v.layers(p.b,8)]),scans]
    })
    console.log(JSON.stringify(walks))
    """
    out = subprocess.run(['node', '-e', script, json.dumps(inputs)],
                         cwd=Path(__file__).resolve().parent, text=True, capture_output=True,
                         check=True, timeout=10)
    return json.loads(out.stdout)


def grid(words):
    """Reconstruct a binary forward grid from the X-first words."""
    assert all(len(w) == j+1 and set(w) <= {'0', '1'} for j, w in enumerate(words))
    return {(j-i, i): 1 for j, w in enumerate(words) for i, c in enumerate(w) if c == '1'}


def combine(steps, counts, depth):
    """Press each button the indicated number of times, using its inverse for negatives."""
    p = HOME
    for button, count in zip(steps, counts):
        if count < 0:
            button = (button[0], sweep(add({}, button[1], -1), 2, 2, depth)[0])
        for _ in range(abs(count)):
            p, tails = compose(p, button, depth)
            assert all(sum(k) >= depth for t in tails for k in t)
    return p


def edge_rates(h, known):
    """Realise a seven-layer half-angle by two MDN multipliers on the edge turns."""
    def unshift(g, axis):
        assert all(p[axis] > 0 for p in g)
        return {(x-int(axis == 0), y-int(axis == 1)): 1 for x, y in g}

    def power(name, exponent):
        if exponent == 0:
            return ''
        return name if exponent == 1 else name+'^'+str(exponent)

    result = []
    for axis in range(2):
        block = {p: 1 for p in h if (p[0] == 0) == bool(axis)}
        inverse, _ = reciprocal(unshift(known[axis], axis), 2, 2, 6)
        rate, _ = sweep(multiply(unshift(block, axis), inverse), 2, 2, 6)
        terms = [power('X', x)+power('Y', y) or '1' for x, y in sorted(rate)]
        result.append('+'.join(terms) or '0')
    return result


def check(executable=None):
    """Compare two independent routes to the angle, point, period and row clocks."""
    steps = [row_turn(j, 8) for j in (0, -1, 1, 2, 3, 4, 5)]
    known = [angle_for_pair(p, 7) for p in steps]
    observed = observations([r for r, _ in CASES])
    assert len(observed) == len(CASES)
    for (inputs, multipliers), (rate, samples, scans) in zip(CASES, observed):
        raw = {}
        for v, h in zip(multipliers, known):
            raw = add(raw, multiply(v, h))
        expected, tail = sweep(raw, 2, 2, 7)
        assert all(sum(q) >= 7 for q in tail)
        assert expected == grid(rate)
        path = [(grid(a), grid(b)) for a, b in samples]
        assert len(path) == 64
        turn = path[1]
        assert turn[0] == complete(turn[1], 2, 8)[0]
        assert angle_for_pair(turn, 7) == expected
        if all(not (set(v)-{(0, 0)}) for v in multipliers):
            assert combine(steps, [v.get((0, 0), 0) for v in multipliers], 8) == turn

        p = HOME
        for k, sample in enumerate(path):
            assert p == sample, (inputs, k)
            if executable and k in (1, 2, 7, 16):
                assert native_chord(executable, p, HOME, 8) == squared_chord(p, HOME, 8)[0]
            p, tails = compose(p, turn, 8)
            assert all(sum(q) >= 8 for t in tails for q in t)
        assert p == HOME

        for n, period, speeds, slots in scans:
            assert len(speeds) == n-1
            assert all(0 <= c < 2**(n-2-max(i-1, 0)) for i, c in enumerate(speeds))
            assert view(combine(steps, speeds, n), n) == view(turn, n)
            assert len({view(q, n) for q in path}) == period == slots
            assert view(path[period % 64], n) == view(HOME, n)
        print(' '.join(inputs), '→', [row[1] for row in scans])
    residual = grid(observed[4][1][1][1])
    assert not cut(residual, 6) and diagonal(residual, 6) == '0101000'
    assert observed[5][1][1] == observed[1][1][2]
    assert observed[-1] == observed[0]
    two = [edge_rates(grid(rate), known) for rate, _, _ in observed]
    assert observations(two) == observed
    print(f'{64*len(CASES)} points, {5*len(CASES)} decoded turns and periods verified.')
    print('All walks reproduced with two edge multipliers.')
    if executable:
        print(f'{4*len(CASES)} native squared chords agree.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None)
