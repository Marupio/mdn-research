"""Recover up to two positive cells from complete corner readings, without a degree cap."""
from functools import lru_cache
from itertools import combinations, product
from math import factorial
from instrument import HEX, observed


def add_scaled(out,key,value):
    out[key] = out.get(key,0)+value
    if not out[key]:
        del out[key]


@lru_cache(maxsize=512)
def signature(cell):
    """Sparse corner readings of one source cell by expanding the eliminated letter."""
    out = {}
    for corner in range(3):
        i,j,k = cell[corner:]+cell[:corner]
        for r in range(i+1):
            for a in range(r+1):
                b = r-a
                mult = factorial(i)//(factorial(a)*factorial(b)*factorial(i-r))
                w = mult*(-1)**r*2**(i-r)*factorial(j+a)*factorial(k+b)
                for h,v in enumerate(HEX[(j+a)%6]):
                    add_scaled(out,(corner,j+k+r,h),w*v)
    return out


def combine(piles):
    out = {}
    for cell,count in piles.items():
        for key,v in signature(cell).items():
            add_scaled(out,key,count*v)
    return out


def arrivals(obs):
    return tuple(min((d for a,d,h in obs if a==c),default=None) for c in range(3))


def address(orders):
    if None in orders or sum(orders)%2:
        return None
    cell = tuple(sum(orders)//2-x for x in orders)
    return cell if min(cell)>=0 else None


def fit(obs,cells):
    """Solve up to two columns using independent rows and test every entry."""
    if not cells or None in cells:
        return None
    u = signature(cells[0])
    a = next(iter(u))
    if len(cells)==1:
        numerators,det = (obs.get(a,0),),u[a]
    else:
        v = signature(cells[1])
        for b in u.keys() | v.keys():
            det = u[a]*v.get(b,0)-v.get(a,0)*u.get(b,0)
            if det:
                numerators = (obs.get(a,0)*v.get(b,0)-v.get(a,0)*obs.get(b,0),
                              u[a]*obs.get(b,0)-obs.get(a,0)*u.get(b,0))
                break
        else:
            return None
    if any(x%det or x//det<=0 for x in numerators):
        return None
    piles = dict(zip(cells,(x//det for x in numerators)))
    return piles if combine(piles)==obs else None


def isolated(obs,corner,m):
    """Hypothesize one initial pile and a second at least two orders later."""
    x,y = (obs.get((corner,m,h),0) for h in range(2))
    u,v = (-2*obs.get((corner,m+1,h),0) for h in range(2))
    # Divide u+vt by x+yt using t²=t−1.
    norm = x*x+x*y+y*y
    p,q = u*(x+y)+v*y, v*x-u*y
    if (p+q)%(norm*(m+2)):
        return
    i = (p+q)//(norm*(m+2))
    if i<0 or (i==0 and (p or q)) or (i and q%(norm*i)):
        return
    for j in range(m+1) if i==0 else [q//(norm*i)-1]:
        if not 0<=j<=m:
            continue
        row = (i,j,m-j)
        cell = row[-corner:]+row[:-corner]
        scale = 2**i*factorial(j)*factorial(m-j)
        a,b = HEX[j%6]
        if x*b!=y*a:
            continue
        weight = x//a if a else y//b
        if weight<=0 or weight%scale:
            continue
        yield cell,weight//scale


def recover(obs):
    """Return distinct supports with counts matching sparse, nonzero corner coordinates."""
    if not obs:
        return [{}]
    first = arrivals(obs)
    answers = []
    for c,m in enumerate(first):
        if m is None:
            continue
        for cell,count in isolated(obs,c,m):
            rem = obs.copy()
            for key,v in signature(cell).items():
                add_scaled(rem,key,-count*v)
            if not rem:
                ans = {cell:count}
            else:
                other = address(arrivals(rem))
                if other==cell:
                    continue
                ans = fit(rem,[other])
                if ans:
                    ans[cell]=count
            if ans and ans not in answers:
                answers.append(ans)
    if None not in first:
        options = [address(t) for t in product(*[(m,m+1) for m in first])]
        for pair in combinations([p for p in options if p is not None],2):
            ans = fit(obs,pair)
            if ans and ans not in answers:
                answers.append(ans)
    return answers


def measured(field):
    """Form the wall readings first, then use only endpoints and neighbours."""
    from check import axes
    import sympy as s
    out = {}
    for c in range(3):
        x,y,z = axes[c:]+axes[:c]
        def edge(a,b):
            raw = s.Poly(field,a).nth(0).subs(x,2-b).expand()
            normal = 2*field.diff(a)-field.diff(b)-field.diff(x)
            inward = s.Poly(normal,a).nth(0).subs(x,2-b).expand()
            return s.Poly(raw,b),s.Poly((inward+raw.diff(b))/2,b)
        left,right = edge(y,z),edge(z,y)
        n = max([2]+[int(poly.degree())+j for pair in (left,right)
                     for j,poly in enumerate(pair) if not poly.is_zero])
        for h in range(2,n+1):
            f = [0]*(h+1)
            for j in (0,1):
                w = factorial(h-j)
                f[j] = w*int(left[j].nth(h-j))
                f[h-j] = w*int(right[j].nth(h-j))
            for a,v in enumerate(observed(f,h-2)):
                add_scaled(out,(c,h-2,a),v)
    return out


if __name__=='__main__':
    from check import X,Y,Z,q,r
    field = 6*X**2*Y**2-X**4-Y**4+q*r
    for f,piles in [(field,{(1,1,0):24,(1,1,1):12}),
                    (field-6*X**2*Y**2*Z,{(2,0,1):12,(0,2,1):12}),
                    (2*q*r-3*r**2,{(1,1,1):24})]:
        obs = measured(f)
        assert obs==combine(piles)
        assert recover(obs)==[piles]
        print('Recovered under two-cell promise:',piles)
    cells = [p for p in product(range(6),repeat=3) if sum(p)<=5]
    tests = [{}, {(0,3,0):1,(0,0,3):1}, {(20,3,2):27,(1,4,13):51}]
    tests.extend({p:3} for p in cells)
    tests.extend({p:2,q:5} for p,q in combinations(cells,2))
    for piles in tests:
        assert recover(combine(piles))==[piles],piles
    print(len(tests),'additional source-level round trips passed.')
