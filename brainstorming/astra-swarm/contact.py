"""Independently check the contact square against two direct origin injections."""
from collections import Counter
from arrivals import rows


def sweep(m,gap=None):
    """Sweep an actual grid, with zero inflow and no truncated boundary."""
    a=Counter({(0,0):m}) if gap is None else Counter({(0,gap):m,(gap,0):m})
    events=Counter()
    digits=set()
    while a:
        nxt=Counter()
        for (i,j),v in a.items():
            if v%2:
                digits.add((i,j))
            if v>=2:
                events[i,j]+=v//2
                nxt[i+1,j]+=v//2
                nxt[i,j+1]+=v//2
        a=nxt
    assert len(digits)==m*(1 if gap is None else 2)
    return digits,events


def check(m):
    """Subtract separate firing counts from joint firings, cell by cell."""
    _,events=sweep(m)
    widths=[len(row) for row in rows(m)]
    for g in range(1,max(widths)+2):
        _,additional=sweep(m,g)
        for (x,y),e in events.items():
            additional[x+g,y]-=e
            additional[x,y+g]-=e
        assert all(k>=0 for k in additional.values())
        if g>=max(widths):
            assert not any(additional.values())
        else:
            # Last common endpoint, at time N+1-g from both piles.
            side=len(widths)//2
            assert all(additional[x,y]>=1 for x in range(side,side+g)
                       for y in range(side,side+g))
        if (m,g)==(16,3):
            # An interior cell can receive more than one extra from EACH parent.
            assert additional[5,6]==additional[6,5]==2
            assert additional[6,6]==2
        if m==4:
            print('mass',m,'gap',g,'additional moves',sum(additional.values()))
    return max(widths)+1


if __name__=='__main__':
    print(sum(check(m) for m in range(2,131)),'joint grids checked')
