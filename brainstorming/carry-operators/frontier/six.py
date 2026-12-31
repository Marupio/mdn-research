"""Enumerate small sixth-degree heat rules using exact facet inequalities."""
from itertools import combinations, product
from math import gcd
from caps import sites, heat, dot


def minus(u, v):
    return tuple(a-b for a,b in zip(u,v))


def cross(u,v):
    a,b,c=u
    x,y,z=v
    return (b*z-c*y,c*x-a*z,a*y-b*x)


def inequalities(points):
    """Return outward normals and bounds of the hull of 0 and the remaining points."""
    vertices = [(0,0,0)]+points
    forms=set()
    for u,v,w in combinations(vertices,3):
        normal=cross(minus(v,u),minus(w,u))
        g=gcd(*normal)
        if not g:
            continue
        normal=tuple(a//g for a in normal)
        c=dot(u,normal)
        values=[dot(x,normal) for x in vertices]
        if max(values)==c:
            forms.add((*normal,c))
        elif min(values)==c:
            forms.add(tuple(-a for a in (*normal,c)))
    return sorted(forms)


def folded(reach, budget):
    """Yield all count vectors up to budget for absolute d, testing even powers."""
    points=sites(reach)
    special=[(1,1),(2,0),(3,1)]
    others=sorted(set(points)-set(special), reverse=True)
    cells=others+special
    v=[heat(n,d,6)[1::2] for n,d in cells]
    levels=[]
    for i,(a,b,c) in enumerate(v):
        if i == len(others):
            break
        levels.append([(x,y,z,t,t-a*x-b*y-c*z) for x,y,z,t in inequalities(v[i+1:])])
    end=v[-3:]
    axes=[cross(end[i-2],end[i-1]) for i in range(3)]
    det=dot(axes[0],end[0])
    assert det
    path=[0]*len(cells)
    def visit(i,u,vv,w,left):
        if i==len(others):
            ratios=[divmod(u*x+vv*y+w*z,det) for x,y,z in axes]
            if any(b or a<0 for a,b in ratios):
                return
            if sum(a for a,b in ratios)>left:
                return
            path[i:]=[a for a,b in ratios]
            if any(path):
                yield {p:k for p,k in zip(cells,path) if k}
            return
        lower,upper=0,left
        for x,y,z,t,scale in levels[i]:
            rhs=t*left-u*x-vv*y-w*z
            if scale>0:
                upper=min(upper,rhs//scale)
            elif scale<0:
                lower=max(lower,-((-rhs)//scale))
            elif rhs<0:
                return
            if lower>upper:
                return
        a,b,c=v[i]
        for j in range(lower,upper+1):
            path[i]=j
            yield from visit(i+1,u-j*a,vv-j*b,w-j*c,left-j)
    yield from visit(0,0,0,0,budget)


def oriented(counts):
    """Assign signs, requiring the odd scores to vanish."""
    sides=[p for p in counts if p[1]]
    odd=[heat(n,d,6)[::2] for n,d in sides]
    for right in product(*(range(counts[p]+1) for p in sides)):
        delta=[2*i-counts[p] for i,p in zip(right,sides)]
        if any(dot(delta,c) for c in zip(*odd)):
            continue
        row={p:k for p,k in counts.items() if not p[1]}
        for (n,d),i in zip(sides,right):
            if i:
                row[n,d]=i
            if i<counts[n,d]:
                row[n,-d]=counts[n,d]-i
        yield row


if __name__=='__main__':
    from sys import argv
    reach,budget=map(int,argv[1:])
    candidates=sorted(folded(reach,budget),key=lambda r:sum(r.values()))
    print('folded',len(candidates),candidates[:2],flush=True)
    got=[]
    for c in candidates:
        if got and sum(c.values())>sum(got[0].values()):
            break
        got.extend(oriented(c))
    print('oriented',len(got),got[:4])
    print('symmetric',next((c for c in candidates if all(d==0 or w%2==0 for (_,d),w in c.items())),None))
