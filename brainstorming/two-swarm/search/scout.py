"""Exhaustive four-cell dependencies at a finite input degree. Run with Python and SymPy."""
import sys
from math import factorial, prod, gcd
from itertools import combinations
import sympy as s


def layer(n):
    return [(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]


def shifted(m, i, j):
    return tuple(t-(a==i)-(a==j) for a,t in enumerate(m))


def columns(n):
    """Lift each cell to layer n by multiplying all by 2**n and carrying."""
    grid = layer(n)
    rows = {p:i for i,p in enumerate(grid)}
    cells = [p for k in range(n+1) for p in layer(k)]
    lift = s.zeros(len(rows),len(cells))
    for col,p in enumerate(cells):
        k = n-sum(p)
        for a in layer(k):
            t = tuple(i+j for i,j in zip(a,p))
            lift[rows[t],col] = 2**sum(p)*factorial(k)//prod(map(factorial,a))
    bubble = s.zeros(len(rows),len(layer(n-4)))
    for col,p in enumerate(layer(n-4)):
        m = tuple(i+2 for i in p)
        for i in range(3):
            for j in range(i,3):
                bubble[rows[shifted(m,i,j)],col] = m[i]*m[j] if i!=j else -m[i]*(m[i]-1)
    # Keep only measurements annihilating every invisible field source.
    readings = []
    for row in bubble.T.nullspace():
        d = s.ilcm(*[a.q for a in row])
        readings.append(row.T*d)
    reduced = s.Matrix.vstack(*readings)*lift
    return cells,lift,bubble,reduced


def primitive(v):
    g = gcd(*v)
    if not g:
        return ()
    if next(x for x in v if x)<0:
        g=-g
    return tuple(x//g for x in v)


def circuits(matrix):
    """Project away two anchors, grouping proportional remainders."""
    vectors = list(zip(*[list(map(int,row)) for row in matrix.tolist()]))
    for i,j in combinations(range(len(vectors)),2):
        u,v=vectors[i],vectors[j]
        a = next(k for k,t in enumerate(u) if t)
        b = next(k for k,t in enumerate(v) if u[a]*t!=v[a]*u[k])
        d = u[a]*v[b]-v[a]*u[b]
        hits={}
        for k in range(j+1,len(vectors)):
            w=vectors[k]
            l = w[a]*v[b]-w[b]*v[a]
            r = u[a]*w[b]-u[b]*w[a]
            key=primitive([d*z-l*x-r*y for x,y,z in zip(u,v,w)])
            assert key, (i,j,k)
            for h in hits.setdefault(key,[]):
                yield (i,j,h,k)
            hits[key].append(k)


def run(n):
    cells,lift,bubble,reduced=columns(n)
    counts={}
    for indices in circuits(reduced):
        coeff, = reduced[:,indices].nullspace()
        coeff = primitive([int(a*s.ilcm(*[t.q for t in coeff])) for a in coeff])
        diff=lift[:,indices]*s.Matrix(coeff)
        iscarry=diff.is_zero_matrix
        positives=sum(t>0 for t in coeff)
        key='carry' if iscarry else min(positives,4-positives)
        if key==2 or key==1:
            print('witness',list(zip(coeff,[cells[i] for i in indices])),flush=True)
            if key==2:
                print('field',bubble.gauss_jordan_solve(diff)[0].T,flush=True)
        counts[key]=counts.get(key,0)+1
    print(n,len(cells),counts,flush=True)


if __name__=='__main__':
    for arg in sys.argv[1:] or ['4']:
        run(int(arg))
