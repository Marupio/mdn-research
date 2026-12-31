"""Direct finite counter checks for the structural proof in binary-circle-walk.tex."""

from math import prod

from walk import H, connector, initial, periods


def test(word, q, start=None):
    """Check exactly one visit per address by indexing all small counter tuples."""
    seen = bytearray(prod(q))
    state = list(start or [0]*len(q))
    before = tuple(state)
    for a in word:
        key = 0
        for x,p in zip(state,q):
            key = key*p+x
        assert not seen[key]
        seen[key] = 1
        state[a] = (state[a]+1)%q[a]
    assert tuple(state) == before
    assert all(seen)
    wraps = [word.count(a)//p for a,p in enumerate(q)]
    assert [w%2 for w in wraps] == [1,1]+[0]*(len(q)-2)
    return wraps


def initial_test(word, q):
    """Check uniqueness of a complete initial block without assuming a return."""
    seen = bytearray(prod(q))
    state = [0]*len(q)
    seen[0] = 1
    for a in word:
        state[a] = (state[a]+1)%q[a]
        key = 0
        for x,p in zip(state,q):
            key = key*p+x
        assert not seen[key]
        seen[key] = 1
    assert all(seen)


def repeated_prefixes(h):
    """Check aligned subblocks of the seed at both smaller principal depths."""
    for q in [(2,2),(4,4,2)]:
        l = prod(q)
        for i in range(0,len(h),l):
            initial_test(h[i:i+l-1],q)
        print(f'  H3 aligned blocks of {l} principal positions, all {len(h)//l} pass')


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('run with assertions')
    for m in (3,4,5):
        q = periods(m)
        h = H(m)
        assert h[-1] == m-1
        print(f'H{m} on {q}, {len(h)} presses, wraps {test(h,q)}')
        if m == 3:
            repeated_prefixes(h)
        else:
            assert h.startswith(H(m-1)[:-1])
            d = q[:-1]
            c = connector(d)
            print(f'  connector {d}, wraps {test(c,d,[0]*(m-3)+[3,0])}')
    prev = b''
    for n in range(3,8):
        m = n-2
        q = (2,2) if m==1 else periods(m)+(2,)
        w = initial(n)
        initial_test(w,q)
        assert w.startswith(prev)
        prev = w
        assert w.count(m) == 1 and w.index(m)+1 == prod(q)//2
        print(f'depth {n}, {prod(q)} principal addresses, '
              f'{4*prod(q)} including Q. New button at full press {4*(w.index(m)+1)}')
