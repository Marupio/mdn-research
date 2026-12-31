"""Exact finite tests of opposite limits, consistent halves and the -7 obstruction."""

from fractions import Fraction

from circle import add, cayley, cut, multiply, reciprocal, shadow, sweep


def point(t):
    """Ordinary rational coordinates, used only after taking a named reading."""
    t = Fraction(t)
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def half_residue(t, n):
    """One-direction principal half of a parameter divisible by four, modulo 2^n."""
    assert t % 4 == 0
    u = 0
    for _ in range(n):
        u = t//2 * (1-u*u) % (1 << n)
    assert (t*(1-u*u)-2*u) % (1 << (n+1)) == 0
    return u


def halves():
    """Compare individual halvings with the second difference condition."""
    for a in range(-16, 17):
        t = 4*a*(1-a)
        first = half_residue(t, 32)
        second = half_residue(first, 31)
        assert first % 4 == second % 2 == 0
    assert [half_residue(t, 3) for t in (0, 0, -8)] == [0, 0, 4]
    assert half_residue(half_residue(-8, 32), 31) % 4 == 2
    print("33 settings, two successive halvings checked. Half residues at 0,1,2 are 0,0,4 mod 8")
    d = 0
    for n in range(1, 65):
        d = -2-d*d
        d %= 1 << (n+1)
        assert ((1+2*d)**2+7) % (1 << (n+3)) == 0
    print("square root of -7 checked through 67 binary places")


def limits():
    """Check both kinds of agreement and finite radii, keeping the exact tails."""
    xy = {(1, 1): 1}
    one = {(0, 0): 1}
    for n in range(1, 15):
        m = 1 << n
        a, b = point(m)
        assert (a+1)**2+b*b == Fraction(4, 1+m*m)
        assert a*a+b*b == 1
        assert (a-1).numerator % (4*m*m) == 2*m*m
        assert b.numerator % (4*m) == 2*m
        depth = n+4
        inv, tail = reciprocal({(0, 0): 1+m}, 2, 2, depth)
        assert sweep(add(one, multiply({(0, 0): 1+m}, inv), -1), 2, 2, depth) == ({}, tail)
        target = cayley(xy, 2, depth)
        for param, first in ((add(xy, {(0, 0): m}), n+1), (multiply(xy, inv), n+3)):
            a_grid, b_grid, tail = cayley(param, 2, depth)
            assert cut(a_grid, first) == cut(target[0], first)
            assert cut(b_grid, first) == cut(target[1], first)
            assert cut(b_grid, first+1) != cut(target[1], first+1)
            for j in range(-4, 5):
                assert shadow(a_grid, j)**2 + shadow(b_grid, j)**2 == 1+shadow(tail, j)
        for j in range(-4, 5):
            h = shadow(xy, j)
            ax, bx = point(h+m)
            ay, by = point(Fraction(h, 1+m))
            assert (ax+1)**2+bx**2 == Fraction(4, 1+(h+m)**2)
            assert (ay-1)**2+by**2 == Fraction(4*h*h, (1+m)**2+h*h)
    print("opposite limits, n = 1..14, nine settings, first differing layers, both XY families and exact finite tails passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    halves()
    limits()
