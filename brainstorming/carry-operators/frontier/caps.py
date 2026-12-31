"""Exact small convex feasibility tests for heat-preserving carries."""
from fractions import Fraction as Q
from math import gcd, lcm


def heat(n, d, m):
    """The first m heat scores, excluding the constant score."""
    v = [1, d]
    for i in range(1, m):
        v.append(d*v[-1] - i*n*v[-2])
    return tuple(v[1:])


def sites(limit):
    """One representative of each reflected pair, including centre cells."""
    return [(n, d) for n in range(1, limit+1) for d in range(n % 2, n+1, 2)]


def whole(v):
    """Clear common denominators and remove the gcd by a positive multiplier."""
    scale = lcm(*(x.denominator for x in v))
    integers = [int(x*scale) for x in v]
    common = gcd(*integers)
    return tuple(x//common for x in integers)


def feasible(columns, target):
    """Nonnegative feasibility. Return a rational solution or a separating linear form."""
    # Phase one with the identity as initial basis and nonnegative right side.
    assert min(target) >= 0
    n, m = len(columns), len(target)
    eye = [tuple(int(i == j) for j in range(m)) for i in range(m)]
    basis = list(range(n,n+m))
    tableau = [list(map(Q, row)) for row in zip(*columns, *eye, target)]
    costs = [0]*n + [1]*m
    for _ in range(2000):
        obj = [sum(costs[b]*x for b, x in zip(basis, entries))
               for entries in zip(*tableau)]
        if obj[-1] == 0:
            w = [Q(0)]*n
            for b,row in zip(basis,tableau):
                if b < n:
                    w[b] = row[-1]
            return w, None
        enter = next((i for i,c in enumerate(costs) if obj[i] > c), None)
        if enter is None:
            return None, whole(obj[n:-1])
        _,_,pivot = min((row[-1]/row[enter],basis[i],i)
                        for i,row in enumerate(tableau) if row[enter]>0)
        basis[pivot] = enter
        r = tableau[pivot]
        new = [x/r[enter] for x in r]
        for i, row in enumerate(tableau):
            if row[enter]:
                tableau[i] = [x-row[enter]*y for x,y in zip(row,new)]
        tableau[pivot] = new
    raise RuntimeError("iteration bound")


def dot(u,v):
    return sum(x*y for x,y in zip(u,v))


def test(limit, order):
    points = sites(limit)
    columns = [(1, *heat(n,d,order)[1::2]) for n,d in points]
    target = (1,)+(0,)*(order//2)
    w, f = feasible(columns, target)
    if f:
        assert dot(f,target)>0 and all(dot(f,c)<=0 for c in columns)
        return None, f
    counts = whole([weight / (2 if d else 1) for weight, (_,d) in zip(w,points)])
    assert min(counts)>=0
    mass = [x*(2 if d else 1) for x,(_,d) in zip(counts, points)]
    assert all(dot(c,mass)==0 for c in list(zip(*columns))[1:])
    return (sum(mass), {p:c for p,c in zip(points,counts) if c}), None


if __name__=='__main__':
    reach=1
    for m in range(2,22,2):
        prev=None
        while reach<=30:
            row, sep = test(reach,m)
            if row:
                if reach>1 and not prev:
                    prev=test(reach-1,m)[1]
                print(m,reach,row,'exclusion',prev,flush=True)
                break
            reach+=1
            prev=sep
