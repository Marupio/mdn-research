"""Exact finite certificates. No scalar readings of the shifts."""
from itertools import combinations_with_replacement
from math import comb, factorial, gcd

from sympy import Poly, symbols

X, Y, Z = symbols("X Y Z")
h = X*Y + Y*Z + Z*X
p = X*Y*Z

# Each value is (source multiplicity, field divided by XYZ).
B = 5*h**3 + 8*h**2 - 10*h*p + 16*h + 45*p**2 - 8*p
cases = {
    (0, 0, 0): (2, 1),
    (1, 1, 1): (12, h),
    (2, 2, 2): (1680, B),
    (4, 1, 1): (1680, B + 56*(-h**2*X + h*p + 2*h*X**2) + 84*p*X**2),
    (4, 4, 4): (3153150,
        165*h**6 + 210*h**5 - 825*h**4*p + 280*h**4 + 4455*h**3*p**2
        - 840*h**3*p + 400*h**3 + 900*h**2*p**2 - 840*h**2*p + 640*h**2
        + 660*h*p**3 + 560*h*p**2 - 800*h*p + 1280*h + 24057*p**4
        - 120*p**3 + 240*p**2 - 640*p),
}


def carry(poly):
    """Use the integer relation Z = 2-X-Y to test exact equality."""
    return Poly(poly.as_expr().subs(Z, 2-X-Y), X, Y, domain="ZZ")


def verify(a, b, k):
    """Verify the certificate in three shifts and check its content."""
    m, factor = cases[a, b, k]
    field = Poly(p*factor, X, Y, Z, domain="ZZ")
    assert all(min(indices) > 0 for indices in field.monoms())
    lap = sum(field.diff(u, u) - field.diff(u, v)
              for u, v in [(X, Y), (Y, Z), (Z, X)])
    assert carry(lap + Poly(m*X**a*Y**b*Z**k, X, Y, Z)).is_zero
    assert gcd(m, int(carry(field).content())) == 1
    print((a, b, k), "verified minimum", m)


def compatible(a, b, k):
    """Test necessary conditions at one pair of faces."""
    w = (1, 1, 0, -1, -1, 0)
    for j in range((1-a-b) % 3, k+1, 3):
        if sum(comb(j, i)*factorial(a+i)*factorial(b+j-i)*w[(a+i) % 6]
               for i in range(j+1)):
            return False
    return True


if __name__ == "__main__":
    for cell in cases:
        verify(*cell)
    candidates = {(a, b, k) for k, b, a in combinations_with_replacement(range(21), 3)
                  if compatible(a, b, k) and compatible(b, k, a) and compatible(k, a, b)}
    assert candidates == set(cases)
    print("Five survivors among 1771 sorted triples with exponents 0 through 20")
