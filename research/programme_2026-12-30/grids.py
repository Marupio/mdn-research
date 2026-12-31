"""Compare finite decimal grids using actual first-layer convolution, without moment formulas."""
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'brainstorming/astra-6-3'))
from square import raw_grid


def patch(degree, limit=8):
    """List all coordinates on one layer strictly below limit on every axis."""
    return [(x, y) for x in range(degree-2*limit+2, limit)
            for y in range(degree-x-limit+1, limit)]


def convolve(left, right, cells):
    """Read selected coefficients from *all* input pairs. Z follows from total degree."""
    shift = (len(left)+len(right)-2)//3
    i, j = np.nonzero(left)
    weights = left[i, j].astype(np.int64)
    out = []
    for x, y in cells:
        a, b = shift+x-i, shift+y-j
        ok = (0 <= a) & (a < len(right)) & (0 <= b) & (b < len(right))
        out.append(int(weights[ok] @ right[a[ok], b[ok]]) % 10)
    return out


def square(grid):
    """All residues, including the far ends, stored in a sufficiently wide accumulator."""
    assert 81*grid.size < 2**31
    side = len(grid)
    result = np.zeros((2*side-1,)*2, dtype=np.int32)
    for i, j in zip(*np.nonzero(grid)):
        result[i:i+side, j:j+side] += grid[i,j]*grid
    return result % 10


def stencil(power, prime):
    """Expand S^power over full displacement triples by single forward steps."""
    row = {(0, 0): 1}
    for _ in range(power):
        new = {}
        for (x, y), v in row.items():
            for pos in ((x+1, y), (x, y+1), (x, y)):
                new[pos] = (new.get(pos, 0) + v) % prime
        row = {k:v for k,v in new.items() if v}
    return row


def lifted(left, right, degree, cells, q, prime):
    """Expand P_(qn) = S^(3q−3) P_n(X^q,Y^q,Z^q) modulo prime, q a prime power."""
    paths = stencil(-degree*(q-1), prime)
    terms = [[((x-i)//q, (y-j)//q, v) for (i,j),v in paths.items()
              if (x-i)%q == (y-j)%q == 0] for x,y in cells]
    needed = sorted({(x,y) for row in terms for x,y,_ in row})
    table = dict(zip(needed, convolve(left, right, needed)))
    return [sum(v*table[x,y] for x,y,v in row) % prime for row in terms]


def trial(n, m, q, prime):
    """Compute four readings, optionally splitting a large grid into residue classes."""
    a, b = raw_grid(n//q), raw_grid(m//q)
    unit = np.ones((1,1), dtype=np.int16)
    aa = square(a)
    return [lifted(u, v, d, cells, q, prime) for u,v,d,cells in
            [(unit,b,-3,patch(-3)), (b,b,-6,patch(-6)), (a,b,-6,patch(-6)),
             (aa,b,-9,[(-9,0)])]]


def main():
    if not __debug__:
        raise RuntimeError('Checks require assertions')
    control, data = [], []
    for m in (400,640):
        old = trial(80,m,1,10)
        for prime,q in [(2,16),(5,5)]:
            assert trial(80,m,q,prime) == [[v%prime for v in row] for row in old]
        control.append(old)
        two = trial(400,5*m,16,2)
        five = trial(400,5*m,25,5)
        obs = [[(5*i+6*j)%10 for i,j in zip(s,t)] for s,t in zip(two,five)]
        print('n=400 m=', 5*m, 'B, BB, AB (cells, nonzero):',
              [(len(v), sum(i != 0 for i in v)) for v in obs[:3]], 'AAB digit:', obs[3][0])
        data.append(obs)
    print("Control differences", [sum(i != j for i,j in zip(s,t)) for s,t in zip(*control)])
    assert control[0][1] != control[1][1] and control[0][2] != control[1][2]
    assert data[0][:3] == data[1][:3]
    assert [r[3][0] for r in data] == [8, 6]


if __name__ == '__main__':
    main()
