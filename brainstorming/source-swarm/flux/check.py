"""Independent exact checks of face measurements on finite forward grids."""
from fractions import Fraction
from itertools import product
from math import factorial, prod

import sympy as s

axes = X, Y, Z = s.symbols('X Y Z')
S = X + Y + Z
q = X*Y + Y*Z + Z*X
r = X*Y*Z


def lap(f):
    """Apply the two independent carry-preserving derivatives."""
    u = f.diff(X) - f.diff(Z)
    v = f.diff(Y) - f.diff(Z)
    return s.expand(u.diff(X) - u.diff(Y)
                    + v.diff(Y) - v.diff(Z))


def trace(f, axis):
    """Retain the zero-index slice perpendicular to axis."""
    return s.Poly(f, axis).nth(0)


def flux(f, axis):
    return trace(3*f.diff(axis) - sum(f.diff(a) for a in axes), axis)


def moment(powers):
    d = sum(powers) + len(powers) - 1
    return Fraction(2**d * prod(factorial(a) for a in powers), factorial(d))


def reading(f, steps=axes):
    return sum(int(c)*moment(p) for p, c in s.Poly(f, *steps).terms())


def equivalent(f, g):
    return s.expand((f-g).subs(Z, 2-X-Y)) == 0


def sweep(f, steps, depth):
    """Return first settled layer and retain the outgoing counts separately."""
    counts = s.Poly(f, *steps).as_dict()
    digits = []
    for n in range(depth):
        for p in [p for p in counts if sum(p) == n]:
            carry, digit = divmod(int(counts.pop(p)), 2)
            if digit:
                digits.append(n)
            if carry:
                for i in range(len(p)):
                    t = list(p)
                    t[i] += 1
                    t = tuple(t)
                    counts[t] = counts.get(t, 0) + carry
    return min(digits, default=None), counts


def check():
    face_h = Y*Z*(Y+Z)
    assert reading(2*face_h) == Fraction(32, 15)
    assert reading(2*Y*Z*face_h, (Y,Z)) == Fraction(64, 15)
    assert equivalent(-lap(r), s.Integer(2))
    a, b = 2*q*r, 2*q*r-3*r**2
    squares = X**2*Y**2 + Y**2*Z**2 + Z**2*X**2
    assert equivalent(-lap(a), 24*r)
    assert equivalent(-lap(b), 6*squares)
    for t in axes:
        assert trace(a,t) == trace(b,t) == 0
        assert s.expand(flux(a-b,t)) == 0
    for m in range(5, 15):
        f = r**2 + 2**m*r
        positive = 8*r - 2*squares + 2**(m-3)*S**4
        assert min(s.Poly(positive,*axes).coeffs()) > 0
        assert equivalent(-lap(f), positive)
        assert sweep(-lap(f), axes, 6)[0] == 5
        for t in axes:
            steps = tuple(u for u in axes if u != t)
            assert sweep(flux(f,t), steps, m+4)[0] == m+3
    cubic = prod(3*t-S for t in axes)
    tests = [(x-y)**2-(y-z)**2 for x,y,z in ((X,Y,Z),(Y,Z,X),(Z,X,Y))]
    for h in [s.Integer(1), X,Y,Z,face_h,cubic,*tests,q]:
        f = a + X**3*Z - 2*Y*Z**2 + Y**4 + 1
        rhs = sum(reading(trace(h,t)*flux(f,t)-trace(f,t)*flux(h,t),
                          tuple(u for u in axes if u != t)) for t in axes)
        assert rhs == 2*reading(-h*lap(f)+f*lap(h))
        assert h == q or lap(h) == 0
    cells = 0
    for i,j,k in product(range(9),repeat=3):
        if i+j+k > 8:
            continue
        cells += 1
        cell = X**i*Y**j*Z**k
        w = reading(cell)
        d = i+j+k+3
        p = [reading(cell*t)/(2*w) for t in axes]
        assert p == [Fraction(v+1,d) for v in (i,j,k)]
        if i == j == k:
            assert reading(cell*cubic)/(8*w) == Fraction(4,(d+1)*(d+2))
        else:
            for n,h in enumerate(tests):
                x,y,z = p[n:]+p[:n]
                if x != z:
                    v = reading(cell*h)/(4*w)
                    assert v == (x-z)*(1-3*y*d/(d+1))
                    assert (1-v/(x-z))/(3*y) == Fraction(d,d+1)
    print(f'Passed Green identity, examples, 10 delays, {cells} single cells.')


if __name__ == '__main__':
    check()
