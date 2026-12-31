"""Independent corner proof by sign tests on residue families, no layer cutoff."""
from itertools import permutations, product
from collections import Counter


def columns(n):
    """One exceptional gap per column can grow by an arbitrary multiple of 12."""
    for h in range(15 if n == 4 else 2):
        for e in range(min(h,1)+1 if n == 4 else 1):
            pattern = (0,)*(n-2) + (e,h)
            yield from sorted(set(permutations(pattern)))


def patterns(n):
    cols = list(columns(n))
    by_parity = {}
    for v in cols:
        by_parity.setdefault(tuple(i%2 for i in v),[]).append(v)
    for u in cols:
        if u != tuple(sorted(u)):
            continue
        for v in cols:
            if list(zip(u,v)) != sorted(zip(u,v)):
                continue
            for bit in range(2):
                par = tuple((x+y+bit)%2 for x,y in zip(u,v))
                for w in by_parity.get(par,[]):
                    rows = list(zip(u,v,w))
                    if rows != sorted(set(rows)):
                        continue
                    if any(sorted(zip(*p)) < rows for p in permutations((u,v,w))):
                        continue
                    for signs in product((1,-1),repeat=n):
                        if signs[0]==1 and max(signs.count(1),signs.count(-1))<=2:
                            yield rows,signs


def corner(rows,signs,k):
    """Return the reason for exclusion, if any."""
    u = [r[k] for r in rows]
    first = [i for i,x in enumerate(u) if x==0]
    # Each vector stores the constant and the coefficients of three
    # independent increments 6n. A common translation cancels.
    def vector(i,axis):
        r = rows[i]
        return (sum(r)//2-r[axis],) + tuple(
            (1-2*(j==axis)) * (g>=3) for j,g in enumerate(r))
    c,a,b = [[vector(i,j%3) for i in range(len(rows))] for j in (k,k+1,k+2)]
    def ge(x,y):
        return all(i>=j for i,j in zip(x,y))
    def gt(x,y):
        return x[0]>y[0] and ge(x,y)
    phase = [(x[0]+3*(s<0))%6 for x,s in zip(a,signs)]
    dirs = sorted(set(phase[i] for i in first))
    if len(dirs)==1 or (len(dirs)==2 and dirs[1]-dirs[0]!=3):
        return 'leading'
    if len(dirs)>2 and max(y-x for x,y in zip(dirs,dirs[1:]+[dirs[0]+6]))>=3:
        return 'leading'
    if max(u)<=1:
        return
    if len(first)==2:
        i,j = first
        l = u.index(1)
        d = (phase[l]-phase[i])%6
        if d>=3:
            i,j = j,i
            d -= 3
        if d==2:
            if gt(c[i],c[j]) or gt(c[j],c[i]) or ge(a[j],a[i]):
                return 'diagonal'
            if (c[i][0]-c[j][0])%6:
                return 'diagonal'
        else:
            p = a if d==0 else b
            if ge(c[j],c[i]) or ge(p[i],p[j]):
                return 'pair'
            if max(u)>=3:
                q = b if d==0 else a
                if ge(q[j],q[l]):
                    return 'lateral'
                if gt(c[j],c[l]):
                    return 'nondecrease'
                if ge(c[j],c[l]) and (c[i][0]-c[j][0])%6 not in (1,2):
                    return 'increase'
    if len(first)==3 and len(dirs)==3:
        x,y,z=first
        if c[x]==c[y]==c[z] and any(gt(c[x],h) for h in c):
            return 'triangle'


def run(n):
    counts = Counter()
    for rows,signs in patterns(n):
        active = [v for v in zip(*rows) if max(v)]
        if not any(all(any(x and s==t for x,s in zip(col,signs)) for col in active)
                   for t in (1,-1)):
            counts['affine']+=1
            continue
        for k in range(3):
            failure = corner(rows,signs,k)
            if failure:
                counts[failure]+=1
                break
        else:
            counts['left']+=1
            if counts['left']<=30:
                print(rows,signs)
    print(n,counts)
    assert counts["left"] == 0


if __name__=='__main__':
    run(3)
    run(4)
