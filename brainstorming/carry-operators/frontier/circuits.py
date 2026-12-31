"""Search positive minimal-dependence patterns among short symmetric rules."""
from functools import cache
from itertools import combinations
from math import gcd
from caps import heat,sites


def best_sparse(order,reach):
    n=order//2
    points=sites(reach)
    cols=[[a*(1 if d==0 else 2) for a in heat(t,d,order)[1::2]] for t,d in points]

    @cache
    def det(idx):
        if not idx:
            return 1
        return sum((-1)**j*cols[i][len(idx)-1]*det(idx[:j]+idx[j+1:])
                   for j,i in enumerate(idx))

    best=None
    for idx in combinations(range(len(points)),n+1):
        v=[(-1)**j*det(idx[:j]+idx[j+1:]) for j in range(n+1)]
        if min(v)<0<max(v) or not any(v):
            continue
        g=gcd(*v)
        row={points[i]:abs(w)//g for i,w in zip(idx,v) if w}
        mass=sum((1+(d>0))*w for (t,d),w in row.items())
        if best is None or mass<best[0]:
            best=(mass,row)
    return best


if __name__=='__main__':
    for m,cap in [(4,4),(6,6),(6,7),(6,8),(6,9),(6,10),(8,9)]:
        print(m,cap,best_sparse(m,cap))
