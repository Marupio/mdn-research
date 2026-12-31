"""Integer certificates for the next slab lifetime, with no evolution of that slab."""
from math import isqrt
from pathlib import Path


def root_up(n):
    """Least integer r with r cubed at least n."""
    r=1
    while r**3<n:
        r=2*r
    lo=0
    while r-lo>1:
        m=(lo+r)//2
        if m**3>=n:
            r=m
        else:
            lo=m
    return r


def upper(B,N,W):
    """Upper bound on the largest in-plane layer including all arrivals."""
    j=root_up((2*B+4)//5)
    t=j*j
    K=2*B//(5*j)
    return N+t+W+2*root_up(B)+2*K


def capacity(T):
    """All possible positive contributions of T + n - d^2 from layers <= T."""
    total=0
    for d in range(isqrt(2*T)+1):
        start=max(d,d*d-T+1)
        start+=(d-start)%2
        end=T-(T-d)%2
        count=(end-start)//2+1
        if count>0:
            total+=(1 if d==0 else 2)*count*(T+(start+end)//2-d*d)
    return total


def naive(T):
    return sum(max(0,T+n-d*d) for n in range(T+1) for d in range(-n,n+1,2))


def run():
    for T in range(120):
        assert naive(T)==capacity(T)
    N=W=0
    for line in Path(__file__).with_name('planes.txt').read_text().splitlines():
        seed,z,B,end,spread,up=map(int,line.split())
        bound=upper(B,N,W)
        D=end-z
        assert D<=bound and (D-W*W)*B<=capacity(D)
        assert spread<=W+2*root_up(B)
        N,W=D,spread
    T=9750000000
    required=(T-W*W)*up
    allowed=capacity(T)
    print('next plane',z+1,'mass',up,'initial layer <=',N,'initial width <=',W)
    print('tested in-plane cutoff',T,'required',required,'available',allowed)
    assert required>allowed
    print('total slab last arrival lies in',T+1+z+1,upper(up,N,W)+z+1)


if __name__=='__main__':
    run()
