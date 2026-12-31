"""Audit all single-position targets through degree 12 in one rational solve."""
from itertools import product
from math import lcm
from pathlib import Path
import sys

from sympy import Matrix, Poly, symbols

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.forward_completion.windows import sites, sweep

x, y = symbols('x y')
z = 2-x-y


def solve_all(d):
    """Use reduced variables and full coefficient columns, with no table of witnesses."""
    outputs = [p for n in range(d+2) for p in sites(2,n)]
    inputs = [p for n in range(d+1) for p in sites(3,n)]
    fields = [x**(i+1)*y**(j+1)*z for i,j in outputs if i+j<=d]
    polynomials = [Poly(f,x,y) for f in fields]
    lhs = [(p.diff(x,y)-p.diff(x,x)-p.diff(y,y)).as_dict() for p in polynomials]
    rhs = [Poly(x**i*y**j*z**k,x,y).as_dict() for i,j,k in inputs]
    # Eliminate only the field columns. The extra rows test consistency.
    a = Matrix([[col.get(pos,0) for col in lhs] for pos in outputs])
    b = Matrix([[col.get(pos,0) for col in rhs] for pos in outputs])
    pivots = list(a.T.rref()[1])
    assert len(pivots) == len(fields)
    c = a[pivots,:].inv() * b[pivots,:]
    residual = a*c - b
    hidden = {}
    for j,target in enumerate(inputs):
        if residual[:,j].is_zero_matrix:
            hidden[target] = lcm(*(int(v.q) for v in c[:,j]))
    expected = {(0,0,0):2, (1,1,1):12, (2,2,2):1680, (4,4,4):3153150,
                (4,1,1):1680, (1,4,1):1680, (1,1,4):1680}
    assert hidden == expected
    print(len(inputs), 'ordered cells, hidden with the stated multiples:', hidden)


def parity():
    """Test the three-bit observation on all 3-layer displays with and without carries."""
    positions = [p for n in range(3) for p in sites(3,n)]
    mixed = [p for p in positions if sum(p)==2 and max(p)==1]
    for bits in product(range(2), repeat=len(positions)):
        cells = dict(zip(positions,bits))
        for moved in (False,True):
            if moved:
                # Superpose translated forward and reverse carries.
                for a in range(3):
                    pos = [int(a==i) for i in range(3)]
                    weight = 2*a-1
                    cells[tuple(pos)] -= 2*weight
                    for i in range(3):
                        p = list(pos)
                        p[i] += 1
                        cells[tuple(p)] += weight
            h = sum(c*x**i*y**j*z**k for (i,j,k),c in cells.items())
            f = Poly(h,x,y)
            q = f.diff(x,y)-f.diff(x,x)-f.diff(y,y)
            visible,tail = sweep(cells,2,3,3)
            assert all(sum(p)>=3 for p in tail)
            assert q.nth(0,0)%2 == sum(visible.get(p,0) for p in mixed)%2
    print('1024 field windows, two displays per window, parity matched')


if __name__ == '__main__':
    solve_all(12)
    parity()
