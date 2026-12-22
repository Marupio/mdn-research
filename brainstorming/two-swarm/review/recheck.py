"""Independent exact recheck. First two rows positive. No corner order fixed."""
from itertools import combinations_with_replacement, permutations

def patterns():
    yield (0,)*4
    for high in range(1,15):
        for p in range(4):
            for q in (None, *[i for i in range(4) if i != p]):
                if high == 1 and q is not None and q < p:
                    continue
                yield tuple(high if i == p else int(i == q) for i in range(4))

def accepts(cols, a, ex):
    b,c = [u for u in range(3) if u != a]
    # Twice exponents, modulo one common translation
    def difference(i,j,u):
        d = (ex[i][u]-ex[j][u])//2
        unbounded = any(cols[v][j if v==u else i]>2 for v in range(3))
        return d, unbounded
    def larger(i,j,u):
        x,up = difference(i,j,u)
        return up or x>0
    def phase(i,u):
        return (ex[i][u]//2 + 3*(i>=2))%6
    base = [i for i,d in enumerate(cols[a]) if d==0]
    rays = [phase(i,b) for i in base]
    if len(set(rays))==1:
        return False
    for t in rays:
        # If one ray is a separating axis, reject.
        crosses = { (0,1,1,0,-1,-1)[u-t] for u in rays }
        if len(crosses)==2:
            return False
    if len(base)!=2 or max(cols[a])<=1:
        return True
    k = cols[a].index(1)
    # Try both orderings of the two tied rows and either axis orientation.
    for i,j in permutations(base):
        for u,v in [(b,c),(c,b)]:
            ray = (phase(k,u)-phase(i,u))%6
            d,up = difference(i,j,a)
            _,down = difference(j,i,a)
            if ray==2 and d%6==0 and (d<=0 or down) and (d>=0 or up) and larger(i,j,u):
                return True
            if ray!=1 or not larger(i,j,a) or not larger(i,j,u) or cols[v][i]<=cols[v][j]:
                continue
            if max(cols[a])==2:
                return True
            small = any((d-g)%6==0 and (g>=d or down) and (g<=d or up) for g in (1,2))
            if larger(k,j,u) and (small or larger(k,j,a)):
                return True
    return False

def survivors():
    col = sorted(patterns())
    # Data for third column indexed by parity.
    parity = {}
    for p in col:
        key = tuple((x-p[0])%2 for x in p)
        parity.setdefault(key,[]).append(p)
    for x,y in combinations_with_replacement(col,2):
        key = tuple((p+q-x[0]-y[0])%2 for p,q in zip(x,y))
        for z in parity[key]:
            if z<y:
                continue
            cols = x,y,z
            if len(set(zip(*cols)))<4:
                continue
            if all(any(max(c) and c[i]==c[i+1]==0 for c in cols) for i in (0,2)):
                continue
            ex = [tuple(sum(r)-2*u for u in r) for r in zip(*cols)]
            if all(accepts(cols,a,ex) for a in range(3)):
                yield cols

if __name__=='__main__':
    found = list(survivors())
    expected = ((0,0,2), (0,2,0), (0,1,1), (10,0,0))
    equivalents = set()
    for a,b,c in permutations(range(3)):
        p,q,r,s = [(row[a],row[b],row[c]) for row in expected]
        for left,right in [((p,q),(r,s)), ((r,s),(p,q))]:
            for positive in permutations(left):
                for negative in permutations(right):
                    equivalents.add(tuple(sorted(zip(*(positive+negative)))))
    assert len(found)==len(equivalents) and set(found)==equivalents
    for cols in found:
        print("positive, positive, negative, negative",list(zip(*cols)))
    print(len(found), "surviving labelled patterns")
