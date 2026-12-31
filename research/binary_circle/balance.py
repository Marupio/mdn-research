"""Measure MDN time offsets using the existing circle engine and squared chords."""

import json
from pathlib import Path
import subprocess
import sys

from circle import add, sweep
from motion import HOME, compose
from shape import diagonal, native_chord, squared_chord
from velocity import grid


DEPTH = 8


def inverse(p):
    """Invert a turn without assuming a finite negative expansion."""
    b, tail = sweep(add({}, p[1], -1), 2, 2, DEPTH)
    assert all(sum(pos) >= DEPTH for pos in tail)
    return p[0], b


def rotate(p, q):
    """Return the settled part of the usual product of two turns."""
    result, tails = compose(p, q, DEPTH)
    assert all(sum(pos) >= DEPTH for tail in tails for pos in tail)
    return result


def positions(rates, expressions):
    """Read only A and B from the time experiment, bypassing its clock projection."""
    script = """
    const v=require('./velocity.js')
    const [rates,expressions,n]=JSON.parse(process.argv[1])
    const w=v.makeWalk(rates,n)
    console.log(JSON.stringify(expressions.map(s=>{
      const p=v.atTime(w.omega,s,n)
      return [s,v.layers(p.a,n),v.layers(p.b,n)]
    })))
    """
    args = json.dumps([rates, sorted(expressions), DEPTH])
    result = subprocess.run(['node', '-e', script, args], cwd=Path(__file__).resolve().parent,
                            text=True, capture_output=True, check=True, timeout=10)
    return {s: (grid(a), grid(b)) for s, a, b in json.loads(result.stdout)}


def check(rates, probe):
    """Compare actual displacement with a prediction from just the X and Y counts."""
    cases = [(k, x-y, f'{x}X+{y}Y+{k-x-y}')
             for k in range(7) for x in range(k+1) for y in range(k+1-x)]
    expressions = {s for _, _, s in cases} | {str(k) for k in range(7)}
    expressions.update(['X', 'Y', 'XY', 'X^2', 'Y^2', '2-XY', '2X+Y', 'X+2Y', '3X', '3Y'])
    expressions.update([f'-{s}' for s in ('1', 'X', 'Y', 'XY', 'X^2', 'Y^2')])
    p = positions(rates, expressions)
    assert p['0'] == HOME
    for s in ('1', 'X', 'Y', 'XY', 'X^2', 'Y^2'):
        assert p['-'+s] == inverse(p[s])

    # Calibrate only once with the observed X offset relative to one unit step.
    offset = rotate(p['X'], inverse(p['1']))
    predicted = {0: HOME}
    for d in range(1, 7):
        predicted[d] = rotate(predicted[d-1], offset)
        predicted[-d] = inverse(predicted[d])

    def chord(a, b):
        result, tail = squared_chord(a, b, DEPTH)
        assert all(sum(pos) >= DEPTH for pos in tail)
        return result

    for k, d, s in cases:
        ordinary = p[str(k)]
        assert rotate(p[s], inverse(ordinary)) == predicted[d]
        assert chord(p[s], ordinary) == chord(predicted[abs(d)], HOME)

    tests = [('X', '1'), ('Y', '1'), ('2X+Y', '3'), ('X+2Y', '3'), ('3X', '3'),
             ('3Y', '3'), ('XY', '1'), ('X^2', '1'), ('Y^2', '1'),
             ('X^2', '2-XY'), ('Y^2', '2-XY')]
    values = []
    for s, baseline in tests:
        a, b = p[s], p[baseline]
        distance = chord(a, b)
        if probe:
            assert native_chord(probe, a, b, DEPTH) == distance
        values.append(distance)
        if rates == ['1']:
            print(f'{s:5} vs {baseline:4}', ' '.join(diagonal(distance, j) for j in range(4, DEPTH)))
    assert values[0] == values[1] == values[2] == values[3]
    assert values[4] == values[5] != values[0]
    assert values[6] and values[7] != values[8]
    assert values[9] == values[10] == chord(predicted[2], HOME)
    print('Rates', rates, len(cases), 'count triples, 6 reversals,',
          len(tests) if probe else 0, 'native chords verified.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    executable = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
    for inputs in (['1'], ['1', '-2', '3', '-1']):
        check(inputs, executable)
