"""Check the constant-term reductions and the Laguerre certificate exactly."""

from collections import Counter
from itertools import product
from math import factorial
import sympy as sy
from check import franel


def euler(g, x):
    """Logarithmic derivative operator x d/dx."""
    return x * g.diff(x)


def bracket(g, h, x, y):
    """Poisson bracket in two log coordinates."""
    return euler(g, x)*euler(h, y)-euler(g, y)*euler(h, x)


def discriminant_checks():
    """Check the two Jacobians and the differential identities of Part IV."""
    x, y, z = sy.symbols('x y z')
    s = x+y+z
    v = 1/x+1/y+1/z
    a = s*v
    b = s**3/(x*y*z)+v**3*(x*y*z)
    assert sy.expand(sum(euler(euler(a,t),t) for t in (x,y,z))-2*(a-3)) == 0
    assert sy.expand(sum(euler(a,t)**2 for t in (x,y,z))-2*(a**2-3*a-b)) == 0
    s, v, a, b = [t.subs(z,1/(x*y)) for t in (s,v,a,b)]
    j = bracket(s,v,x,y)
    k = bracket(a,b,x,y)
    disc = a**2+18*a-27-4*b
    assert sy.expand(j-(x-y)*(x-1/(x*y))*(y-1/(x*y))) == 0
    assert sy.expand(j**2-disc) == 0
    assert sy.expand(k**2-9*(b**2-4*a**3)*disc) == 0
    assert sy.expand(2*s*bracket(j,v,x,y)-(2*a**2+18*a-12*s**3)) == 0
    print('Euler derivatives, both Jacobians and discriminant derivative passed.')


def endpoint_moments():
    """Build endpoint powers by a lattice walk, including the boundary at m=0."""
    grid = Counter({(0,0,0): 1})
    f_values = []
    b_values = []
    for m in range(17):
        f_values.append(grid[0,0,0])
        b_values.append(sum(grid[i-1,j-1,2-i-j]*2*factorial(3)
                            // (factorial(i)*factorial(j)*factorial(3-i-j))
                            for i in range(4) for j in range(4-i)))
        following = Counter()
        for point, value in grid.items():
            following[point] -= 2*value
            for i,j in product(range(3),repeat=2):
                if i != j:
                    child = list(point)
                    child[i] -= 1
                    child[j] += 1
                    following[tuple(child)] -= value
        grid = following
    return f_values, b_values


def recurrence_checks():
    """Test (5) to (7) without differentiating any polynomial."""
    f, b = sy.symbols('f b')
    a = 1-f
    counts, moments = endpoint_moments()
    assert counts == [franel(n) for n in range(len(counts))]
    for n in range(13):
        if n:
            assert ((n+1)**2*counts[n+1]+(7*n*n+7*n+2)*counts[n]
                    -8*n*n*counts[n-1]) == 0
        laplace = (n+1)*(a*a-3*a-b)-(a-3)*f
        jacobian = (f-(n+1)*a)*(a*a+18*a-27-4*b)+f*(a*a+9*a-3*b)
        for identity in (laplace,jacobian):
            coeff = sy.Poly(identity,f,b).terms()
            assert sum(c*(moments if j else counts)[n+i] for (i,j),c in coeff) == 0
    print('Independent integer walk passed the Franel and both moment identities.')


def integral_check():
    """Prove the polynomial certificate modulo the Laguerre differential equation."""
    x,n,y,z = sy.symbols('x n y z')
    g = (n**2*y**3+9*n*(n-1)*x*y**2*z/4
         +x*(3*n-(6*n-4)*x)*y*z**2/2
         +x*(-sy.Rational(1,2)+(3*n-2)*x/2+(3*n-2)*x**2/(3*n))*z**3)
    target = -z**3+n**2*((1+3*n)*y**3+(24*n-16)*(y-x*z/n)**3)/12
    deriv = g.diff(x)+z*g.diff(y)+((x-1)*z-n*y)/x*g.diff(z)
    assert sy.cancel(g-deriv-target) == 0
    assert g.subs({x:0,y:1}) == n**2
    print('Laguerre polynomial certificate verified symbolically.')


if __name__ == '__main__':
    discriminant_checks()
    recurrence_checks()
    integral_check()
