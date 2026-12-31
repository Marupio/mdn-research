"""Compare integer directional carries to an independent periodic finite-volume solve."""
from math import cos, pi
import numpy as np


def pair(a,b,scale_step):
    """Exact closed outputs for D(p)=p/2+p^3. scale_step=K*h must be integral."""
    d = abs(a-b)
    odd = (a+b)%2
    square = scale_step**2
    # t+t^3/(K*h)^2=d. Compare t with 2m (odd total) or 2m-1 (even).
    # Extra units for the smaller channel are floor(t/2) or nearest, ties down.
    lo,hi = 0,d//2+1
    while hi-lo>1:
        m = (lo+hi)//2
        k = 2*m+odd-1
        lhs = k*(square+k*k)
        if lhs < d*square or (odd and lhs==d*square):
            lo = m
        else:
            hi = m
    small = min(a,b)+lo
    large = a+b-odd-small
    return (large,small) if a>=b else (small,large)


def initial(x):
    return 1+np.cos(2*np.pi*x)/8


def carry(n):
    """Sample one repeated period. Even transverse indices and odd alternate."""
    steps = n*n//128
    assert steps%2==0 and steps*128==n*n
    scale = n**4
    east = [round(scale*(1+cos(2*pi*k/n)/8)/2) for k in range(0,n,2)]
    north = east[:]
    start = sum(east)+sum(north)
    rows = []
    for step in range(steps):
        right,left,row = [],[],[]
        for a,b in zip(east,north):
            u,v = pair(a,b,scale//n)
            right.append(u)
            left.append(v)
            row.append((a+b)%2)
            assert u+v+row[-1]==a+b and min(u,v)>=0
        rows.append(bytes(row))
        if step%2:
            east,north = right[-1:]+right[:-1],left
        else:
            east,north = right,left[1:]+left[:1]
    assert sum(east)+sum(north)+sum(map(sum,rows))==start
    return east,north,rows


def finite_volume(n):
    """Independent floating reference. Period 1, time step h^2/8, final time 1/128."""
    u = initial(np.arange(n)/n)
    assert n*n%16==0
    for step in range(n*n//16):
        p = (np.roll(u,-1)-u)*n
        flux = p*(0.5+p*p)
        u += (flux-np.roll(flux,1))/(8*n)
    return u


def third(u):
    return 2*np.mean(u*np.cos(6*pi*np.arange(len(u))/len(u)))


def test():
    # q=2 corresponds to p=1, so 8 incoming X, no Y, scale_step=4 gives 6 and 2.
    assert pair(8,0,4)==(6,2)
    assert pair(2,0,1)==(2,0)
    assert pair(9,1,4)==(7,3)
    ref = finite_volume(512)
    coarse = finite_volume(256)
    print("Reference third cosine 256, 512:",third(coarse),third(ref))
    print("Reference mean absolute change on doubling:",np.mean(abs(coarse-ref[::2])))
    print(" N    steps    mean abs error    third cosine     mean deposited")
    for n in (32,64,128,256,512):
        a,b,rows = carry(n)
        u = (np.array(a)+np.array(b))/n**4
        deposits = sum(map(sum,rows))*2/n**5
        error = np.mean(abs(u-ref[::1024//n]))
        print(f'{n:4d} {len(rows):6d} {error:16.8g} {third(u):15.8g} {deposits:16.8g}')
    assert error<1e-4 and third(u)>0.001


if __name__=='__main__':
    test()
