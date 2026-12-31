"""Independent direct change of basis on every small rectangle, plus finite MDN tests."""
from fractions import Fraction as F
from math import comb, factorial, lcm

from certificate import LOW, HIGH, WIDTH, TIME, bound


def monomials(degree, extent, boxes):
    """Yield Bernstein coefficients for all powers on each interval, scaled by a common integer."""
    h = extent/boxes
    scale = factorial(degree)*h.denominator**degree

    def transform():
        for a in range(boxes):
            for index in range(degree+1):
                row = []
                for n in range(degree+1):
                    # Average all n-fold products of the endpoints with index right endpoints.
                    k = sum(comb(index, j)*comb(degree-index, n-j)*(a+1)**j*a**(n-j)
                            for j in range(n+1))
                    integer = k*scale*h**n/comb(degree, n)
                    assert integer.denominator == 1
                    row.append(integer.numerator)
                yield tuple(row)
    return list(transform()), scale


def direct(sign, values, depth):
    """Recreate each even heat polynomial by integrating -Pzz/2 in t."""
    c = list(map(F, values.split()))
    scale = lcm(*(x.denominator for x in c))
    k = len(c)-1
    coeffs = [[0]*(2*k+1) for _ in range(k+1)]
    for degree, value in enumerate(c):
        b = int(value*scale)
        for j in range(degree+1):
            i = 2*(degree-j)
            coeffs[j][i] += b
            if i:
                b, remainder = divmod(-b*i*(i-1), 2*(j+1))
                assert remainder == 0
    coeffs[1][0] += sign*scale
    z, sz = monomials(2*k, WIDTH, 2**depth)
    t, st = monomials(k, TIME, 2**depth)
    total = 0
    for x in z:
        poly = [sum(a*b for a,b in zip(row,x)) for row in coeffs]
        for y in t:
            v = sum(a*b for a,b in zip(poly,y))
            total += max(0, v)
    return sign*(WIDTH*TIME*total/(scale*sz*st*len(z)*len(t))-c[0])/2


def sweep(mass):
    """Track one grid by individual pair exchanges, including every pending cell."""
    grid = {(0, 0): mass}
    count = 0
    while True:
        pair = next((p for p,v in grid.items() if v >= 2), None)
        if pair is None:
            break
        x, y = pair
        grid[pair] -= 2
        for p in ((x+1, y), (x, y+1)):
            grid[p] = grid.get(p, 0)+1
        count += 1
    sites = [(x+y, x-y) for (x,y),v in grid.items() if v]
    assert len(sites) == mass
    assert 2*count == sum(n for n,d in sites) == sum(d*d for n,d in sites)
    assert sum(d**4-6*n*d*d+3*n*n+2*n for n,d in sites) == 0
    return count


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('run with assertions')
    for mass in range(1,129):
        count = sweep(mass)
        if mass in (4,8,16):
            print(mass, count, 'pair exchanges')
    print('Exact time, second and corrected fourth moments pass for piles 1 to 128')
    for sign, coeff in ((-1, LOW), (1, HIGH)):
        b = direct(sign, coeff, 7)
        assert b == bound(sign, coeff, 7)
        print('Direct control points agree exactly for sign', sign, b)
