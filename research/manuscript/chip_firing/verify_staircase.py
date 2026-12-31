"""Verify the examples and finite families in the staircase note.

Run python3 -B verify_staircase.py with assertions enabled. Coordinates are
ordinary lattice sites. No cutoffs. Only Python's standard library is needed.
"""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, groupby, product
from math import comb


def stabilize(piles):
    """Forward sweep, recording each site's arrivals, firings and remainder."""
    assert all(n >= 0 for n in piles.values())
    rows = {}
    for (x,y), n in piles.items():
        if n:
            rows.setdefault(x+y, Counter())[x] += n
    stable, fires, arrivals = Counter(), Counter(), []
    while rows:
        t = min(rows)
        row = rows.pop(t)
        arrivals.append((t, len(row), row[min(row)]))
        for x, n in row.items():
            v = x, t-x
            if n % 2:
                stable[v] = 1
            if n >= 2:
                fires[v] = n//2
                dest = rows.setdefault(t+1, Counter())
                dest[x] += n//2
                dest[x+1] += n//2
    assert sum(stable.values()) == sum(piles.values())
    return stable, fires, arrivals


@lru_cache(None)
def profile(m):
    """Compute the single-pile width, box and edge test by direct simulation."""
    digits, fires, rows = stabilize({(0,0): m})
    B = max(w for t,w,b in rows)
    k = max(x for x,y in digits)
    assert rows[-1][0] == 2*k-1
    assert all(x<=k and y<=k and (x,y)!=(k,k) for x,y in digits)
    assert all(digits[k,k-i] == digits[k-i,k] == 1 for i in range(1,B))
    peaks = [t for t,w,b in rows if w == B]
    edges = tuple(rows[t+1][2] for t in peaks[:-1])
    assert set(edges) <= {2,3}
    return digits, fires, k, B-1, edges


def add_translated(dest, table, i, j):
    """Accumulate one translated table without discarding multiplicities."""
    for (x,y), v in table.items():
        dest[x+i,y+j] += v


def check(m, gaps):
    """Test pointwise exchange, total lower bound and equality classification."""
    digits, fires, k, W, edges = profile(m)
    assert gaps and 1 <= min(gaps) <= max(gaps) <= W
    length = sum(gaps)
    starts = list(accumulate(gaps, initial=0))
    U, separate, piles = Counter(), Counter(), {}
    for x in starts:
        y = length-x
        piles[x,y] = m
        add_translated(U, digits, x, y)
        add_translated(separate, fires, x, y)
    combined, joint, _ = stabilize(piles)
    E = sum(joint.values()) - sum(separate.values())
    D = sum(v//2 for v in U.values())
    A = (length**2 + sum(d*d for d in gaps))//2
    residual = U.copy()
    predicted = separate.copy()
    for i,j in zip(starts,starts[1:]):
        for x in range(k+i,k+j):
            for y in range(k+length-j,k+length):
                predicted[x,y] += 1
            residual[x,k+length-j] -= 1
        for y in range(k+length-j,k+length-i):
            residual[k+i,y] -= 1
    for t in range(k,k+length):
        residual[k+length,t] += 1
        residual[t,k+length] += 1
    final, extra, _ = stabilize(residual)
    predicted.update(extra)
    assert final == combined and predicted == joint
    assert E >= A + D - len(gaps)
    sharp = E == A + D - len(gaps)
    runs = [len(list(group)) for d,group in groupby(gaps) if d==1]
    if m in (4,5):
        assert E == A + sum(comb(r,2) for r in runs)
    criterion = (min(gaps)==W and 3 not in edges) or (
        m in (4,5) and max(runs,default=0)<3)
    assert sharp == criterion, (m, gaps, E, A, D)
    return A, D, E, sharp


def check_additional():
    """Check the first-contact test and the interaction at a cut gap."""
    for m in range(2,257):
        W = profile(m)[3]
        rows = stabilize({(0,0):m})[2]
        for g in range(2,W+1):
            t = next(t for t,width,_ in rows if width==g+1)
            row = [m]
            for _ in range(t):
                row = [a//2+b//2 for a,b in zip([0]+row,row+[0])]
            row = [a for a in row if a]
            assert (row[0]==1 and row[1]<=5) == check(m,(g,))[-1]
    assert check(24,(4,))[:3] == (16,3,18)
    left = {(0,7):30, (1,6):30}
    right = {(6,1):30, (7,0):30}
    assert profile(30)[3] == 4
    assert sum(profile(30)[1].values()) == 111
    a,p,_ = stabilize(left)
    b,q,_ = stabilize(right)
    assert sum(p.values()) == sum(q.values()) == 347
    assert set(a) & set(b) == {(j,j) for j in range(7,12)}
    assert sum(stabilize({**left, **right})[1].values()) == 734
    assert sum(stabilize(a+b)[1].values()) == 40


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    check_additional()
    for m,g in [(4,(2,)),(4,(1,2)),(4,(1,1,1)),(8,(2,)),
                (16,(4,4)),(28,(4,)),(64,(6,))]:
        print('M, gaps',m,g,'A, D, E, equality',check(m,g))
    cases = exact = 0
    for m in range(2,65):
        W = profile(m)[3]
        for size in range(1,10 if m in (4,5) else 5):
            for g in product(range(1,W+1),repeat=size):
                exact += check(m,g)[-1]
                cases += 1
    print(cases,'layouts,',exact,'attain equality')
