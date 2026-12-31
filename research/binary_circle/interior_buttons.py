"""Can symmetric time inputs reproduce any turn in the starting compass group?

Decode visible B diagonals from the existing experiments, with 110 and 0110
controlled by symmetric binary grids and 011 by an ordinary count.
"""

from argparse import ArgumentParser
from functools import lru_cache
import json
from math import comb
from pathlib import Path
import subprocess
from time import monotonic

from interior import encode, label
from motion import compose
from velocity import grid


def start(d):
    """Number of cells strictly below layer d."""
    return d*(d+1)//2


def divide(bits, degree):
    """Cancel X+Y in a homogeneous bit polynomial of the given degree."""
    out = 0
    for i in range(degree):
        if bits >> i & 1:
            out |= 1 << i
            bits ^= 3 << i
    assert not bits
    return out


def first_half(bits, degree):
    """Store only the X half of a symmetric diagonal, including any middle bit."""
    assert all((bits >> j ^ bits >> (degree-j)) & 1 == 0 for j in range(degree+1))
    return bits & ((1 << (degree//2+1))-1)


@lru_cache(maxsize=None)
def read_row(row, d):
    """Recover the three new control blocks from the changed B bits on layer d+1."""
    h = divide(row, d+1)
    count = h >> d
    s = sum((comb(d-1, j) & 1) << j for j in range(d))
    q = h ^ ((s << 1) if count else 0)
    reflected = sum(((q >> j) & 1) << (d-1-j) for j in range(d))
    interior = divide(q ^ reflected, d-1)
    left = q ^ (interior << 1)
    return first_half(left, d-1), count, first_half(interior, d-2)


def recover(measured, n, predict):
    """Decode a B word without using the unknown control settings."""
    x = y = xy = 0
    for d in range(1, n-1):
        changes = measured ^ predict(x, y, xy)
        row = (changes >> start(d+1)) & ((1 << (d+2))-1)
        p, q, r = read_row(row, d)
        x |= p << (d*d//4)
        y |= q << (d-1)
        xy |= r << ((d-1)*(d-1)//4)
    return x, y, xy


def symmetric(depth):
    """List all symmetric time words on the first depth layers, X half first."""
    terms = []
    for d in range(depth):
        for j in range(d//2+1):
            term = label(d-j, j)
            if j != d-j:
                term += '+'+label(j, d-j)
            terms.append(term)
    return ['+'.join(term for i, term in enumerate(terms) if mask >> i & 1) or '0'
            for mask in range(1 << len(terms))]


def observations(n, inputs, queries):
    """Apply each individual time in the existing JS engine. Also observe combined settings."""
    script = """
    const v=require('./velocity.js'),fs=require('node:fs')
    const [n,inputs,queries]=JSON.parse(fs.readFileSync(0,'utf8'))
    function read(p){return [v.layers(p.a,n),v.layers(p.b,n)]}
    const tabs=inputs.map((expressions,j)=>{
      const basis=['0','0','0']
      basis[j]='1'
      const omega=v.makeWalk(basis,n).omega
      return expressions.map(s=>read(v.atTime(omega,s,n)))
    })
    console.log(JSON.stringify([tabs,queries.map(row=>read(v.makeWalk(row,n).samples[1]))]))
    """
    run = subprocess.run(['node', '-e', script], input=json.dumps([n, inputs, queries]),
                         cwd=Path(__file__).resolve().parent, capture_output=True, text=True,
                         check=True, timeout=20)
    tables, targets = json.loads(run.stdout)
    return [[(grid(a), grid(b)) for a, b in tab] for tab in tables], targets


def check(n, full):
    """Test the normal button route, then optionally enumerate all three-control tuples."""
    start_time = monotonic()
    inputs = [symmetric(n-2), [str(i) for i in range(1 << (n-2))], symmetric(n-3)]
    queries = [['1'], ['0', '1'], ['0', '0', '1'], ['1', '-2', '3', '-1'],
               ['Y'], ['Y', '0', '-1'], ['X+Y', '2', 'XY'], ['0', '0', '0', '1']]
    (xs, ys, zs), targets = observations(n, inputs, queries)

    @lru_cache(maxsize=None)
    def predicted(x, y, z):
        p = compose(xs[x], ys[y], n)[0]
        return encode(compose(p, zs[z], n)[0][1])

    for query, (a, b) in zip(queries, targets):
        x, y, z = recover(encode(grid(b)), n, predicted)
        assert compose(compose(xs[x], ys[y], n)[0], zs[z], n)[0] == (grid(a), grid(b))
        settings = (inputs[0][x], inputs[1][y], inputs[2][z])
        print('Target', ', '.join(query), '->', ' | '.join(settings))
    total = len(xs)*len(ys)*len(zs)
    assert total == 1 << (start(n-1)-1)
    print(n, 'layers, choices', len(xs), len(ys), len(zs), 'total', total, flush=True)
    if not full:
        return
    number = 0
    for x, ax in enumerate(xs):
        for y, by in enumerate(ys):
            p = compose(ax, by, n)[0]
            for z, cz in enumerate(zs):
                (a, b), tails = compose(p, cz, n)
                assert all(sum(pos) >= n for tail in tails for pos in tail)
                assert recover(encode(b), n, predicted) == (x, y, z)
                number += 1
        if number % 131072 == 0:
            print('Verified', number, 'elapsed', round(monotonic()-start_time, 2), flush=True)
    assert number == total
    print('Decoded all', number, 'time triples from B alone. Cached prefixes', predicted.cache_info())


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--layers', type=int, default=5, choices=range(3, 9))
    parser.add_argument('--all', action='store_true', help='enumerate all triples up to seven layers')
    args = parser.parse_args()
    if args.all and args.layers > 7:
        parser.error('The eight-layer exhaustive test has more than 134 million points.')
    check(args.layers, args.all)
