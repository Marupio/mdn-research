"""Direct checks independent of the gap proof. Run with Python 3 and SymPy."""
import sympy as s
from math import factorial, prod

axes = X,Y,Z = s.symbols("X Y Z")
S = X+Y+Z
r = X*Y*Z
q = X*Y+Y*Z+Z*X


def change(f,a,b):
    """Carry-preserving derivative."""
    return f.diff(a)-f.diff(b)


def source(f):
    return -s.expand(sum(change(change(f,a,b),a,b)
                         for a,b in ((X,Y),(Y,Z),(Z,X)))/2)


def face(f,a):
    """Keep the zero slice, then eliminate one remaining direction by a face carry."""
    b,c = [v for v in axes if v!=a]
    return s.expand(s.Poly(f,a).nth(0).subs(c,2-b))


def slope(f,a):
    return face(sum(change(f,a,b) for b in axes),a)


def equal(f,g):
    return s.expand((f-g).subs(Z,2-X-Y))==0


def verify(a,b,u,v):
    assert equal(source(a),u) and equal(source(b),v)
    assert not equal(u,v)
    assert all(face(a-b,x)==0 for x in axes)
    assert all(c>0 and c.is_integer for p in (u,v) for c in s.Poly(p,*axes).coeffs())


def check():
    # Prior 1 versus 3 control, with integer fields.
    a = 2*q*r
    verify(a,a-3*r**2,24*r,6*(X**2*Y**2+Y**2*Z**2+Z**2*X**2))
    assert all(slope(3*r**2,x)==0 for x in axes)
    # Same-layer 1 versus 3 family with factorial weights.
    for base in [(0,0,0),(1,0,2),(2,3,1)]:
        m = [3+i for i in base]
        def term(steps):
            powers = [i-j for i,j in zip(m,steps)]
            return prod(t**n/factorial(n) for t,n in zip(axes,powers))
        h = sum(term(d) for d in [(1,0,0),(0,1,0),(0,0,1)])
        one = 3*term((1,1,1))
        three = sum(term(d) for d in [(3,0,0),(0,3,0),(0,0,3)])
        assert s.expand(source(h)-one+three)==0 and not equal(one,three)
        assert all(face(h,x)==slope(h,x)==0 for x in axes)
    # Five matching observations. Do the sixth calculation before face reduction.
    a = 6*X**2*Y**2-X**4-Y**4+q*r
    h = 6*X**2*Y**2*Z
    b = a-h
    u,v = 24*X*Y+12*r, 12*(X**2+Y**2)*Z
    verify(a,b,u,v)
    assert face(u-v,Z)==s.expand(24*X*(2-X))
    assert [slope(h,t) for t in axes]==[0,0,s.expand(12*X**2*(2-X)**2)]
    # Try the odd clamped multiplier from the prediction and a changed display.
    odd = r**2*(X-Y)
    assert all(face(odd,t)==slope(odd,t)==0 for t in axes)
    print("Odd trial, expanded source:",source(odd))
    for f in [h,a,b,odd]:
        g = f+(S-2)*(X**2*Z-Y**3+2)
        assert equal(source(f),source(g))
        assert all(face(f-g,t)==slope(f-g,t)==0 for t in axes)
    print("Exact 1:3, three factorial examples, 2:2 missing slope and carry checks passed.")


if __name__=="__main__":
    check()
