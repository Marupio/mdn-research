"""Exact layer-budget obstructions with integer upper and lower certificates."""
from fractions import Fraction
from math import comb, gcd, lcm
from caps import heat


def locations(m):
    return [(n,d) for n in range(1,m+1) for d in range(-n,n+1,2)]


def bezout(a,b):
    """Return s,t with s*a + t*b = gcd(a,b) for a>0."""
    g=gcd(a,b)
    if a==g:
        return 1,0,g
    t=pow(b//g,-1,a//g)
    if 2*t>a//g:
        t-=a//g
    return (g-t*b)//a,t,g


def combine(x,a,y,b):
    return [a*u+b*v for u,v in zip(x,y)]


def certificate(m):
    """Integer column elimination. Attach an identity block for the signed witness."""
    points=locations(m)
    base={}
    for i,p in enumerate(points):
        col=[p[0],*heat(*p,m),*(int(j==i) for j in range(len(points)))]
        for k in range(m,-1,-1):
            if col[k]==0:
                continue
            if k not in base:
                base[k]=col if col[k]>0 else [-v for v in col]
                break
            prev=base[k]
            a,b=prev[k],col[k]
            s,t,g=bezout(a,b)
            if t:
                base[k]=combine(prev,s,col,t)
            col=combine(col,a//g,prev,-b//g)
        # Bound the active matrix by reducing off-diagonal values.
        for k in sorted(base):
            for j in range(k-1,-1,-1):
                if j in base and (q:=base[k][j]//base[j][j]):
                    base[k]=combine(base[k],1,base[j],-q)
    g=base[0][0]
    lin=[Fraction(1,g)]
    for k in range(1,m+1):
        lin.append(-sum(c*x for c,x in zip(lin,base[k]))/base[k][k])
    denom=lcm(*(x.denominator for x in lin))
    coeff=[int(x*denom) for x in lin]
    signed=base[0][m+1:]
    return g,denom,coeff,signed


def direct(n,d,m):
    """Independent heat scores from Gaussian moment coefficients."""
    out=[]
    for j in range(1,m+1):
        h=0
        factor=1
        for a in range(j//2+1):
            h+=comb(j,2*a)*factor*(-n)**a*d**(j-2*a)
            factor*=2*a+1
        out.append(h)
    return [n,*out]


def verify(m,data):
    """A divisibility witness and a matching signed stencil force exactness."""
    g,denom,coeff,signed=data
    assert coeff[0]*g==denom and g>0
    vectors=[direct(n,d,m) for n,d in locations(m)]
    for col in vectors:
        assert sum(v*c for v,c in zip(col,coeff))%denom==0
    assert [sum(v*c for v,c in zip(row,signed)) for row in zip(*vectors)]==[g]+[0]*m


if __name__=='__main__':
    for degree in range(2,21,2):
        data=certificate(degree)
        verify(degree,data)
        print(degree,data[0],lcm(*range(1,degree+1)),max(x.bit_length() for x in data[-1]))
