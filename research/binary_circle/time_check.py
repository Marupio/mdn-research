"""Check the MDN-time experiment by direct rotation, independent angle recovery and counting."""

import json
from itertools import product
from pathlib import Path
import subprocess
import sys

from circle import add, complete, cut, multiply, sweep
from motion import HOME, compose
from rows import angle_for_pair, edges, row_turn
from shape import native_chord, squared_chord, view
from velocity import combine, grid


def sample():
    """Ask the JS experiment for time, coordinates, press counts and path comparisons."""
    script = """
    const t=require('./time.js'),v=require('./velocity.js')
    function record(s,n){
      const p=s.p
      return [v.layers(p.time,n-2),v.layers(p.a,n),v.layers(p.b,n),p.counts,s.exact,s.edges,s.full]
    }
    const data=[]
    for(const mixed of [false,true]){
      for(const n of [4,5,6]){
        const m=t.model(n,mixed)
        const all=Array.from({length:2**t.offset(n-2)},(_,mask)=>{
          const a=t.indices.map((_,i)=>mask>>i&1)
          return record(m.state(a,a.reduce((s,j)=>s+j,0)),n)
        })
        data.push([mixed,n,all])
      }
      const m=t.model(8,mixed)
      for(const route of [Array.from({length:16},(_,i)=>1+i%2),[1,1,1,2,2,2,0,4,3,5,4,0,0],
                           [4,4,7,8,9,0,1,2,10,20,19,18],Array(64).fill(1)]){
        data.push([mixed,8,route,m.paths(route).map(row=>row.map(q=>record(q,8)))])
      }
    }
    console.log(JSON.stringify(data))
    """
    result = subprocess.run(['node', '-e', script], cwd=Path(__file__).resolve().parent,
                            text=True, capture_output=True, check=True, timeout=15)
    return json.loads(result.stdout)


def direction(index):
    """Translate the X-first index of a cell into its exponent pair."""
    layer = 0
    while index > layer:
        index -= layer+1
        layer += 1
    return layer-index, index


def settle(raw, depth):
    """Keep a certified prefix and check the location of the outgoing terms."""
    digits, rest = sweep(raw, 2, 2, depth)
    assert all(sum(q) >= depth for q in rest)
    return digits


def check(probe):
    """Run independent tests on all time grids through four layers and selected longer paths."""
    turns = [row_turn(j, 8) for j in (0, -1, 1, 2, 3, 4, 5)]
    clocks = [turns[0], combine(turns, [1, -2, 3, -1], 8)]
    rates = [angle_for_pair(p, 7) for p in clocks]
    tables = []
    for index, button in enumerate(turns):
        powers = [HOME]
        for _ in range(2**(6-max(0, index-1))-1):
            powers.append(compose(powers[-1], button, 8)[0])
        tables.append(powers)
    checked = full = native = 0
    for mixed, n, *data in sample():
        omega = rates[mixed]
        if n < 8:
            observed = data[0]
            seen = set()
            cells = (n-2)*(n-1)//2
            for mask, (time, a, b, counts, exact, readings, full_time) in enumerate(observed):
                t = {direction(i): 1 for i in range(cells) if mask >> i & 1}
                assert grid(time) == t
                assert grid(full_time['layers']) == t and full_time['ones'] == len(t)
                assert tuple(readings) == edges(({}, t), n-2)
                p = (grid(a), grid(b))
                assert complete(p[1], 2, n)[0] == p[0]
                assert settle(multiply(t, omega), n-1) == angle_for_pair(p, n-1)
                assert exact == (not settle(add(t, {(0, 0): -len(t)}), 14))
                assert len(counts) == n-1
                seen.add(view(p, n))
                full += 1
            assert len(seen) == len(observed) == 2**cells
            print('Mixed' if mixed else '110', n, 'layers,', len(seen), 'unique point pairs')
            continue

        route, paths = data
        raw, previous = [{}, {}, {}], [HOME, HOME, HOME]
        steps = {}
        for k, row in enumerate(paths):
            x, y = direction(route[k-1]) if k else (0, 0)
            for j, (site, record) in enumerate(zip(((x, y), (y, x), (0, 0)), row)):
                time, a, b, counts, exact, readings, full_time = record
                if k:
                    raw[j] = add(raw[j], {site: 1})
                assert settle(raw[j], n-2) == grid(time)
                settled, tail = sweep(raw[j], 2, 2, 36)
                assert not tail and grid(full_time['layers']) == settled
                assert full_time['ones'] == len(settled) == k
                assert edges(({}, settle(raw[j], 14)), 14) == tuple(readings)
                if all(i < 3 for i in route[:k]):
                    assert sum(readings) == 2*k
                assert exact == (not settle(add(raw[j], {(0, 0): -k}), 14))
                p = grid(a), grid(b)
                combined = HOME
                for table, count in zip(tables, counts):
                    if count:
                        combined = compose(combined, table[count], n)[0]
                assert p == combined
                assert angle_for_pair(p, n-1) == settle(multiply(raw[j], omega), n-1)
                if k:
                    # Independently check the increments and the path composition law.
                    before = previous[j]
                    inverse = (before[0], settle(add({}, before[1], -1), n))
                    step = compose(inverse, p, n)[0]
                    assert angle_for_pair(step, n-1) == settle(multiply({site: 1}, omega), n-1)
                    assert steps.setdefault(site, step) == step
                    assert compose(before, steps[site], n)[0] == p
                    if j == 2:
                        assert step == clocks[mixed]
                if probe and k in (1, 2) and j != 2:
                    assert native_chord(probe, p, HOME, n) == squared_chord(p, HOME, n)[0]
                    native += 1
                previous[j] = p
                checked += 1
            if row[0][4]:
                assert previous[0] == previous[1] == previous[2]

    for n in (4, 5, 6, 7, 8):
        period = 2**(n-3)
        pairs = {frozenset(settle({(1, 0): x, (0, 1): y}, n-2))
                 for x, y in product(range(period), repeat=2)}
        assert len(pairs) == period**2
    print(full, 'time grids and', checked, 'path positions verified,', native, 'native chords.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None)
