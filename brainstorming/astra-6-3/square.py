"""An exact modular convolution check that does not use the Franel formulas."""

from math import comb
import numpy as np
from check import triple


def raw_grid(n):
    """Return coefficients on layer −3, shifted by (n,n,n), modulo ten.

    Z is suppressed, as total degree fixes it. Form all three finite endpoint
    differences and divide their product by (1+X+Y)^3 in the polynomial ring.
    """
    edge = np.array([(-1)**n * comb(n,k) % 10 for k in range(n+1)],
                    dtype=np.int16)
    pair = np.zeros((2*n+1, 2*n+1), dtype=np.int16)
    pair[n,n] = 1
    pair[n:2*n+1,0] -= edge
    pair[0,n:2*n+1] -= edge
    pair[:n+1,:n+1] += np.outer(edge, edge)
    pair %= 10
    side = 3*n+1
    g = np.zeros((side,side),dtype=np.int16)
    g[:2*n+1,:2*n+1] = pair
    for i,t in enumerate(edge):
        if t:
            g[i:i+2*n+1,n-i:3*n+1-i] -= t*pair
    g %= 10
    for d in range(3):
        for r in range(1,side-d):
            i = np.arange(r+1)
            j = r-i
            g[i[1:],j[1:]] -= g[i[:-1],j[1:]]
            g[i[:-1],j[:-1]] -= g[i[:-1],j[1:]]
            g[i,j] %= 10
        assert not np.any(g[i,j])
    return g


def square_cell(g,n,point):
    """Compute one coefficient by direct convolution of a residue grid with itself."""
    x,y,z = point
    assert x+y+z == -6
    tile = g[:2*n+x+1,:2*n+y+1]
    return int(np.sum(tile*tile[::-1,::-1])) % 10


def sample(g,n):
    """Compare the entire part of the initial layer with all coordinates below 8."""
    return {(x,y,-3-x-y):int(g[n+x,n+y]) for x in range(-17,8)
            for y in range(-17,8) if -3-x-y < 8}


def run():
    """Compare with small native grids, then exhibit a finite witness pair."""
    for n in (2,3,7,12):
        raw = triple(n,n,n)
        expected = np.zeros((3*n+1,3*n+1),dtype=np.int16)
        for (x,y,z),v in raw.items():
            expected[n+x,n+y] = v%10
        assert np.array_equal(raw_grid(n),expected)
    print('Four complete residue grids matched the existing triple() function.')
    readings = []
    for n in (200,400):
        g = raw_grid(n)
        h = sample(g,n)
        result = square_cell(g,n,(-6,0,0))
        print(n,'terms:',len(h),'digits,',sum(v!=0 for v in h.values()),
              'nonzero, probe',h[-3,0,0], 'squared digit', result)
        readings.append((h,result))
    assert readings[0][0] == readings[1][0]
    assert [r[1] for r in readings] == [4,0]
    print('Original patches identical. Squared digits disagree.')


if __name__ == '__main__':
    run()
