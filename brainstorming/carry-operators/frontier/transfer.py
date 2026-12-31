"""Attack binary plane estimates with concentrated, delayed, split and diffuse inputs."""
from collections import Counter
from random import Random
from horizon import root_up, upper
from planes import plane


def pulses(M):
    """Generate input budgets. Keys are planar (x,y), never integer axis readings."""
    r=root_up(M)
    T=max(1,r*r//100)
    rand=Random(803+M)
    yield 'one', {(0,0):M}
    yield 'twins', {(r,0):M//2,(0,r):M-M//2}
    yield 'delayed', {(T,T):M-1,(0,0):1}
    yield 'far', {(M,0):M//2,(0,M):M-M//2}
    for name,h,width in [('near',T,r),('edge',r*r,r),('broad',2*r*r,4*r)]:
        pts=Counter()
        for _ in range(256):
            n=rand.randrange(h+1)
            z=min(width,n)
            d=rand.randrange(-z,z+1)
            if (d+n)%2:
                d+=1 if d<z else -1
            pts[(n+d)//2,(n-d)//2]+=M//256
        pts[(0,0)]+=M%256
        yield name,+pts


def run():
    checked=0
    for B in (400,4096,13824):
        for name,incoming in pulses(B):
            n0=max(map(sum,incoming))
            w0=max(abs(i-j) for i,j in incoming)
            digits,above=plane(incoming)
            depth=max(map(sum,digits))
            width=max(abs(i-j) for i,j in digits)
            Q=sum(above.values())
            assert sum(incoming.values())==B
            assert depth<=2*n0+3*root_up(B)**2 and depth<=upper(B,n0,w0)
            assert width<=w0+2*root_up(B)
            assert depth*B>=2*Q
            assert sum((i-j)**2*c for (i,j),c in digits.items())==(
                sum((i-j)**2*c for (i,j),c in incoming.items())+2*Q)
            print(B,name,n0,w0,depth,width,Q)
            checked+=1
    # A sparse, deliberately nonconcentrated family emits nothing.
    for B in (100,999,12345):
        digits,above=plane({(i,0):1 for i in range(B)})
        assert len(digits)==B and not above
    print(checked,'positive spreads, 3 counterexamples to unconditional amplification')


if __name__=='__main__':
    run()
