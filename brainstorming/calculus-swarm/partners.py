"""Check the two phase laws by grid convolution, calculus and finite sweeps."""
from itertools import product
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.forward_completion.windows import add, multiply, sweep

X, Y, Z = ({p: 1} for p in [(1,0,0), (0,1,0), (0,0,1)])
ONE = {(0,0,0): 1}


def scale(f, a):
    return {p:a*c for p,c in f.items() if a*c}


def diff(f, axis):
    """Differentiate along the selected axis minus Z before any re-expression."""
    out = {}
    for pos, c in f.items():
        for j, sign in ((axis, 1), (2, -1)):
            if pos[j]:
                q = list(pos)
                q[j] -= 1
                q = tuple(q)
                out[q] = out.get(q,0) + sign*c*pos[j]
    return {p:c for p,c in out.items() if c}


def lap(f, tau):
    u, v = diff(f,0), diff(f,1)
    return add(add(diff(u,0),diff(v,1)),diff(u,1),-tau)


def residual(a, h, tau):
    return (add(diff(a,1),diff(h,0)),
            add(add(diff(h,1),diff(a,0),-1),diff(h,0),-tau))


def times_w(a, h, tau):
    return (add(multiply(X,a),multiply(Y,h),-1),
            add(multiply(X,h),multiply(Y,add(a,h,tau))))


def exponent(n, p):
    r = 0
    while n % p == 0:
        n //= p
        r += 1
    return r


def check_modes(tau):
    a,h = ONE,{}
    p = tau+2
    for n in range(1,97):
        a,h = times_w(a,h,tau)
        assert residual(a,h,tau) == ({},{})
        assert not lap(h,tau) and not lap(a,tau)
        divisor = gcd(*h.values())
        assert divisor == p**exponent(n,p)
        assert a[n,0,0] == 1 and (n,0,0) not in h
        if n <= 10:
            for base in (2,3,4,6,10):
                for f in [a,h]:
                    digits, tail = sweep(f, base, 3, n+2)
                    full = add(digits,tail)
                    # Compare after shifting a whole grid through the carry relation.
                    moved = multiply(full,add(add(X,Y),Z))
                    assert not sweep(add(moved,f,-base),base,3,n+4)[0]
                ca, ch = (add(*sweep(f,base,3,n+1)) for f in (a,h))
                for defect in residual(ca,ch,tau):
                    assert not sweep(defect,base,3,n+4)[0]


def check_visibility(tau,base,depth):
    """Enumerate each independent degree. Count invisible H with distinct P."""
    a,h = ONE,{}
    p = tau+2
    worst, total = 0, 0
    for n in range(1,depth):
        a,h = times_w(a,h,tau)
        mod = base**(depth-n)
        seen = set()
        for c,d in product(range(mod), repeat=2):
            total += 1
            # Input coefficients are c + lambda*d.
            obs = add(scale(h,c),add(a,h,tau),d)
            if any(v%mod for v in obs.values()):
                continue
            other = add(scale(a,c),h,-d)
            if not any(v%mod for v in other.values()):
                continue
            assert not sweep(obs,base,3,depth)[0]
            bits = sweep(other,base,3,depth)[0]
            assert bits
            seen.add(tuple(sorted(bits.items())))
            # Find the best lift of the hidden coefficient via congruences.
            # Axis coefficient d must vanish, so a lift with d=0 is optimal.
            assert d == 0
        assert len(seen)+1 == gcd(mod,p**exponent(n,p))
        if base % p == 0:
            e = exponent(base,p)
            r = (exponent(n,p)+e-1)//e
            worst = max(worst,r)
            if r:
                # Check the last ambiguous window and the next (resolved) one.
                q = base // (p**e)
                witness = mod//p * q**r
                assert sweep(scale(a,witness),base,3,depth)[0]
                assert not sweep(scale(h,witness),base,3,depth+r-1)[0]
                assert sweep(scale(h,witness),base,3,depth+r)[0]
        else:
            assert not seen
    return total,worst


if __name__ == '__main__':
    for tau in (0,1):
        check_modes(tau)
        print("tau",tau,"96 powers, both channels, carry tests through degree 10")
        for b,d in ((2,8),(3,6),(4,5),(6,4),(10,3)):
            print("base", b, "depth", d, "coefficient pairs and required layers",
                  check_visibility(tau,b,d))
