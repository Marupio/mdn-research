"""Finite induction certificate for positive firing differences on diagonals.

Represent a positive integer by 1, 2, 3, or 4 for all values at least 4.
Only the three output classes 0, 1, >=2 are inspected, so 4 represents the
whole final input interval exactly under the local operation. All words
are read from the centre outwards. No enumeration bound on word length.
"""
from collections import deque


def classify(previous, value):
    """Track 1* B* 1? where B means a value >=2. -1 is a forbidden word."""
    if previous == 2:
        return -1
    if value >= 2:
        return 1
    return 2 if previous == 1 else 0


def send(left, right):
    """Next outward drop from its two parents, clipped at two."""
    return min(2, left//2+(right+1)//2)


def verify(odd):
    """Exhaust the reachable states. Remember a shortest witness for each state."""
    # The next row starts at displacement 0 on an odd-to-even step, otherwise 1.
    # The empty prefix is the only state whose last input is zero.
    # The emitted prefix cannot contain a zero. Only the last emission can be zero.
    # State = input syntax, last input, output syntax, last positive output.
    initial=(0,0,0,0)
    found={initial:()}
    queue=deque([initial])
    transitions=0
    while queue:
        state=queue.popleft()
        before,a,after,last=state
        word=found[state]
        if a:
            tip=send(a,0)
            final=classify(after,tip) if tip else after
            assert final!=-1,word
            assert (tip>0)==(a>=2),word
            if not tip:
                if before==0:
                    # All inputs were one. Remain there or become empty.
                    assert final==0 and last in (0,1),word
                else:
                    # A mixed row that just shrank must expand next.
                    assert last==2,word
        for b in range(1,5):
            ib=classify(before,b)
            if ib==-1:
                continue
            if not a and not odd:
                ob,newlast=after,last
            else:
                newlast=send(a,b)
                assert newlast>0
                ob=classify(after,newlast)
                assert ob!=-1,word+(b,)
            nxt=(ib,b,ob,newlast)
            transitions+=1
            if nxt not in found:
                found[nxt]=word+(b,)
                queue.append(nxt)
    return len(found),transitions


def one_step(row,odd):
    """Apply the full integer update to one half-row for the negative control."""
    padded=((0,) if odd else ())+row+(0,)
    out=tuple(p//2+(q+1)//2 for p,q in zip(padded,padded[1:]))
    return out[:-1] if out and out[-1]==0 else out


def widths(row,odd):
    """Count the firing sites for a specified positive initial drop sequence."""
    seen=[]
    while row:
        seen.append(2*len(row)-1+odd)
        row,odd=one_step(row,odd),not odd
    return seen


if __name__=='__main__':
    for odd in (False,True):
        print('Odd starting layer',odd,'states and allowed transitions',verify(odd))
    # This word violates the invariant. A merely decreasing positive firing
    # profile q=(1,2,4,2,1) does not suffice to make every loss permanent or brief.
    assert widths((2,1,1),False)==[5,4,3,4,3,2,1]
    print('Relaxed starting shape, firing widths',widths((2,1,1),False))
