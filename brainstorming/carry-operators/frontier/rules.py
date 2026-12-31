"""Mixed-layer designs. Each key is (right steps, up steps) from a parent."""
from heapq import heappop, heappush


def reflected(*parts):
    """Convert (layer, nonnegative displacement, per-cell count) to a stencil."""
    out = {}
    for n, d, weight in parts:
        assert 0 <= d <= n and n > 0 and (n-d)%2 == 0 and weight > 0
        for delta in {d,-d}:
            pos = ((n+delta)//2, (n-delta)//2)
            assert pos not in out
            out[pos] = weight
    return out


FOUR = reflected((12,0,1),(16,6,1),(28,0,1))
FIVE = reflected((3,3,1),(9,3,1),(12,0,1))
SIX = reflected((3,3,1),(6,0,1),(7,3,1),(10,0,1))
SEVEN = reflected((1,1,2),(2,2,1),(4,0,1))
EIGHT = reflected((1,1,1),(3,1,1),(3,3,1),(5,1,1))
TWELVE = reflected((4,0,6),(4,2,2),(4,4,1))
SIXTY_FOUR = reflected((6,0,32),(6,2,7),(6,4,8),(6,6,1))
TWENTY_FOUR = reflected((1,1,1),(3,1,1),(3,3,1),(5,5,1),(6,0,4),(6,2,6))
ORDINARY = {(1,0):1,(0,1):1}
DESIGNS = (FOUR,FIVE,SIX,SEVEN,EIGHT,TWELVE,SIXTY_FOUR,TWENTY_FOUR)


def plus(a,b):
    """Raw integer addition with positions retained."""
    out = {p:v for p,v in a.items() if v}
    for p,w in b.items():
        out[p] = out.get(p,0)+w
        if out[p] == 0:
            del out[p]
    return out


def times(a,b):
    """Integer convolution. No output positions are discarded."""
    out = {}
    for (i,j),w in a.items():
        for (s,t),v in b.items():
            p = (i+s,j+t)
            out[p] = out.get(p,0)+w*v
    return {p:v for p,v in out.items() if v}


def scale(a, w):
    return {p:v*w for p,v in a.items() if v*w}


def sweep(raw, rule, depth, base=None):
    """Sparse forward sweep with signed quotients and complete unswept remainder."""
    assert all(i >= 0 and j >= 0 and i+j > 0 for i,j in rule)
    assert all(i >= 0 and j >= 0 for i,j in raw)
    if base is None:
        base = sum(rule.values())
    assert base >= 2
    active = raw.copy()
    queue = []
    for i,j in raw:
        if i+j < depth:
            heappush(queue, (i+j,i))
    digits, trace = {}, {}
    while queue:
        n,i = heappop(queue)
        j = n-i
        q,r = divmod(active.pop((i,j)),base)
        if r:
            digits[i,j] = r
        if q:
            trace[i,j] = q
            for (a,b),w in rule.items():
                p = (i+a,j+b)
                if p not in active and n+a+b < depth:
                    heappush(queue, (n+a+b,i+a))
                active[p] = active.get(p,0)+q*w
    return digits, {p:v for p,v in active.items() if v}, trace


def verify(raw, rule, result, base=None):
    """Check the raw polynomial identity, including the far boundary."""
    digits, rest, trace = result
    if base is None:
        base=sum(rule.values())
    assert plus(raw,times(trace,rule)) == plus(plus(digits,rest),scale(trace,base))


def measure():
    """Compare the same number of counters at the origin under different rules."""
    print('input base   last   nonzero   group_moves   firing_cells')
    for count in (64,1024,10000):
        raw = {(0,0):count}
        for rule in DESIGNS:
            result = sweep(raw,rule,4000)
            digits, rest, trace = result
            verify(raw,rule,result)
            assert not rest and sum(digits.values()) == count
            print(count,sum(rule.values()),max(map(sum,digits)),len(digits),
                  sum(trace.values()),len(trace))


if __name__ == '__main__':
    measure()
