"""Two equal binary piles on the same diagonal, exactly to extinction."""


def work(m, gap=None):
    """Single pile if gap is None, otherwise m each at (0,gap),(gap,0)."""
    row = [m] if gap is None else [m]+[0]*gap
    if gap is not None:
        row[-1] += m
    mass = sum(row)
    q = settled = moment = t = 0
    while row:
        assert row == row[::-1] and sum(row)+settled == mass
        fired = [v//2 for v in row]
        left = sum(row)-2*sum(fired)
        settled += left
        moment += t*left
        q += sum(fired)
        out = [i+j for i,j in zip([0]+fired,fired+[0])]
        if not any(out):
            break
        lo = next(i for i,n in enumerate(out) if n)
        row = out[lo:len(out)-lo]
        t += 1
    assert settled == mass and moment == 2*q
    return q


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Checks require assertions')
    assert work(4)==5 and [work(4,k) for k in range(5)]==[15,11,14,10,10]
    print('H, single, then excess work for gap/H = 0, 1/2, 1, 5/4, 3/2, 2')
    for h in (4,8,16,32,64):
        base = work(h**3)
        excess = [work(h**3,k*h//4)-2*base for k in (0,2,4,5,6,8)]
        assert min(excess)==0 and excess[-1]==0
        print(h,base,*excess)

