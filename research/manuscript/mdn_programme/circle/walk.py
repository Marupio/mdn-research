"""A simultaneous principal walk. 0 is L, 1 is R, 2 is N, then successive pairs.

H(m) is a cycle, with its closing edge. The infinite principal word extends
its cut path H(m)[:-1]. Insert three Q's before each principal edge.
"""

from math import prod


def periods(m):
    """The visible old counters F_m, before the new period-two button arrives."""
    return (1 << m, *(1 << b for b in range(m, 1, -1)))


def seed():
    """Four copies of one bracket. Its displacement is (30, 30, 4)."""
    p = (bytes((0, 1, 0, 0))*4)[:-1]
    s = bytes(1-x for x in p)
    n = bytes([2])
    return ((p+n)*2+(s+n)*2)*4


def outer(q):
    """Hamiltonian tour of the outer factors, starting at zero."""
    word = bytes(q[0])
    for i, period in enumerate(q[1:], 1):
        pre = bytes([i])*(period-1)
        word = b''.join(pre+bytes([b]) for b in word)
    return word


def connector(d):
    """Return a tour of D, starting at (outer=0,j=3,i=0)."""
    if prod(d)>1<<20:
        raise ValueError("finite demo limited to small connectors")
    o = outer(d[:-2])
    i = len(d)-1
    j = i-1
    a = bytes([i]*5+[j]*3)
    b = bytes([i]+[j]*2+[i]*4+[j])
    first, second = (a*16)[:-1], (b*16)[:-1]
    return b''.join((first if h < len(o)//2 else second)+bytes([c])
                    for h, c in enumerate(o))


def label_times(c, d):
    """Locate all labels of the connector by running its integer counters."""
    a = [0]*len(d)
    a[-2] = 3
    masks = [p//2-1 for p in d]
    times = {}
    for t, b in enumerate(c):
        if not any(x & r for x, r in zip(a, masks)):
            assert c[t-1] == len(d)-1
            times[tuple(a)] = t
        a[b] = (a[b]+1) % d[b]
    assert len(times) == (1 << len(d))
    return times


def lift(old, q):
    """Splice copies of the old cut path into a new cycle on (2q,4)."""
    m = len(q)
    d = tuple(2*p for p in q)
    c = connector(d)
    times = label_times(c, d)
    starts = list(times.values())
    count = len(starts)
    shift = count//2
    # Use a direct test of the half-turn pairing as a debugging check.
    labels = list(times)
    for k, label in enumerate(labels):
        twin = tuple(x ^ (d[r]//2 if r in (0, 1, m-1) else 0)
                     for r, x in enumerate(label))
        assert twin == labels[(k+shift) % count]
    r = labels.index((0,)*m)
    z = bytes([m])
    replay = (old[:-1]+z)*3
    out = bytearray()
    for _ in range(count):
        s = (r+shift) % count
        r = (s+1) % count
        out.extend(replay)
        if r:
            out.extend(c[starts[s]:starts[r]-1])
        else:
            out.extend(c[starts[s]:])
            out.extend(c[:starts[r]-1])
        out.extend(z)
    assert len(out) == 4*prod(d)
    return bytes(out)


def H(m):
    """Return H_m. Kept finite and simple for pencil checks at m=3,4,5."""
    if not 3 <= m <= 5:
        raise ValueError("finite demo supports m=3..5")
    word = seed()
    for r in range(3, m):
        word = lift(word, periods(r))
    return word


def initial(n):
    """Return the principal letters separating the first d_n/4 principal stops."""
    if n < 3:
        return b''
    m = n-2
    if m < 3:
        return seed()[:(4 if m==1 else 32)-1]
    h = H(m)[:-1]
    return h+bytes([m])+h


def presses(n):
    """Yield actual full presses as button indices into motion.panel(n)."""
    if n < 3:
        yield from (0,)*((1 << n)-1)
        return
    for c in initial(n):
        yield from (0, 0, 0, c+1)
    yield from (0, 0, 0)
