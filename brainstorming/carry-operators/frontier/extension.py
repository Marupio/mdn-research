"""Finite certificate examples for extending a prescribed prefix. No grid is expanded by mass."""
from math import comb, factorial, lcm
from caps import feasible, heat
from certificates import direct
from rules import plus, scale, times


def shifted(m,L):
    """Signed copy of the origin with mass one at sites strictly past layer L."""
    return {(k*(L+1),k*(L+1)):(-1)**(k+1)*comb(m+1,k) for k in range(1,m+2)}


def difference(s,layer):
    """One symmetric order-s difference on an even layer."""
    assert layer>=s and layer%2==s%2==0
    return {((layer-s)//2+k,(layer+s)//2-k):(-1)**k*comb(s,k) for k in range(s+1)}


def score(raw,m):
    """Check using explicit coefficients, separately from the feasibility routine."""
    return [sum(c*direct(i+j,i-j,k) for (i,j),c in raw.items()) for k in range(1,m+1)]


def reserve(raw,minimum):
    for p,c in minimum.items():
        raw[p]=max(raw.get(p,0),c)


def pay(raw,L,m,bound,symmetry):
    """Cancel scores of the positive reserves by nonnegative rational weights."""
    target=[-x for x in score(raw,m)]
    signs=[-1 if c<0 else 1 for c in target]
    cells=[(i,n-i) for n in range(L+1,bound+1) for i in range(n+1)]
    cols=[[s*a for s,a in zip(signs,heat(i+j,i-j,m))] for i,j in cells]
    weights,sep=feasible(cols,list(map(abs,target)))
    if sep is not None:
        raise ValueError('The requested finite support did not suffice')
    D=lcm(*(v.denominator for v in weights))
    out=plus(scale(raw,D),{p:int(D*w) for p,w in zip(cells,weights) if w})
    if symmetry:
        out=plus(out,{(j,i):v for (i,j),v in out.items()})
    assert min(out.values())>0 and score(out,m)==[0]*m
    return out


def build(first,L,m,bound,symmetry=True):
    """Return F,P,J from the proof and an even diagonal whose counts can be tuned."""
    assert first and all(0<sum(p)<=L and c>0 for p,c in first.items())
    assert m%2==0 and m>=4
    J=shifted(m,L)
    F=plus(first,scale(times(first,J),-1))
    layer=max(m,2*(L//2+1))
    needs={}
    for s in range(4,m+1,2):
        reserve(needs,{p:abs(c) for p,c in difference(s,layer).items()})
    for p,c in F.items():
        if c<0:
            needs[p]=needs.get(p,0)-c
    reserve(needs,scale(J,-1))
    K=1+max(bound,max(max(p) for p in [*F,*J,*needs]))
    needs[K,K]=1
    P=pay(needs,L,m,bound,symmetry)
    assert min(plus(P,J).values())>0 and min(plus(P,F).values())>0
    return F,P,J,layer


def extend(parts,b):
    """Build the positive stencil for radix b at or above the sufficient threshold."""
    F,P,J,layer=parts
    A=sum(P.values())
    q,v=divmod(b-A,A)
    assert b>=A*A and q>=v
    return plus(plus(F,scale(P,1+q)),scale(J,v))


def run():
    for first,L,m,bound,sym in [
            ({(1,0):1,(0,1):1},4,6,14,True),
            ({(1,0):1,(2,1):3},3,4,10,False),
            ({(1,0):1,(0,1):1},1,8,13,True)]:
        parts=build(first,L,m,bound,sym)
        _,P,_,layer=parts
        A=sum(P.values())
        print('L',L,'degree',m,'symmetric',sym,'reach',max(map(sum,P)),'threshold',A*A)
        count=0
        for b in [A*A,A*A+1,A*A+A-1,3*A*A+19]:
            base=extend(parts,b)
            assert score(base,m)==[0]*m
            for s in range(4,m+1,2):
                for sign in [-1,1]:
                    rule=plus(base,scale(difference(s,layer),sign))
                    assert min(rule.values())>0 and sum(rule.values())==b
                    assert {p:v for p,v in rule.items() if sum(p)<=L}==first
                    if sym:
                        assert rule=={(j,i):c for (i,j),c in rule.items()}
                    assert score(rule,s)==[0]*(s-1)+[sign*(2**s)*factorial(s)]
                    count+=1
        print(count,'tuned stencils checked')


if __name__=='__main__':
    run()
