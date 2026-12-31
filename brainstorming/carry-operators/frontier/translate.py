"""Exact conversion between ordinary and mixed rules at bases seven and eight."""

from itertools import product
from random import Random
from subprocess import check_output
from sys import argv
from rules import SEVEN, EIGHT, ORDINARY, plus, scale, times, sweep, verify

U = {(1,0):2,(2,0):1}
V = {(0,1):2,(0,2):1,(2,2):1}
ONE = {(0,0):1}
X = {(1,0):1}
Y = {(0,1):1}


def powers(p,deg):
    out=[ONE]
    for _ in range(deg):
        out.append(times(out[-1],p))
    return out


def expand(raw,sub=(U,V)):
    """Replace each ordinary U or V step by a complete mixed grid."""
    right = powers(sub[0],max((i for i,j in raw),default=0))
    up = powers(sub[1],max((j for i,j in raw),default=0))
    out = {}
    for (i,j),c in raw.items():
        out = plus(out,scale(times(right[i],up[j]),c))
    return out


def window(raw,rule,depth,base=7):
    """Return only a reader's visible digits after checking the finite identity."""
    result=sweep(raw,rule,depth,base)
    verify(raw,rule,result,base)
    return result[0]


def decode(raw,depth,rule=SEVEN,sub=(U,V)):
    """For scalar linear part, return ordinary digits and full mixed remainder."""
    base=sum(rule.values())
    coeff=sub[0][1,0]
    assert plus(*sub)==rule and sub[1][0,1]==coeff
    digits={}
    remaining=raw
    for n in range(depth):
        diff=window(remaining,rule,n+1,base)
        assert all(sum(p)==n for p in diff)
        inv=pow(coeff,-n,base)
        row={p:(inv*c)%base for p,c in diff.items()}
        digits.update(row)
        remaining=plus(remaining,scale(expand(row,sub),-1))
    result=sweep(remaining,rule,depth,base)
    verify(remaining,rule,result,base)
    assert not result[0]
    return digits,result[1]


def row_text(raw,n):
    return ''.join(str(raw.get((n-i,i),0)) for i in range(n+1))


def native(path,raws,rule,sub):
    base=sum(rule.values())
    inp=''.join(str(len(r))+' '+''.join(f'{i} {j} {w} ' for (i,j),w in r.items())+'\n'
                for r in raws)
    lines=check_output([path,str(base)],input=inp,text=True).splitlines()
    assert len(lines)==len(raws)
    for line,raw in zip(lines,raws):
        it=iter(map(int,line.split()))
        out={(i,j):w for i,j,w in zip(it,it,it) if w}
        digits,rest,_=sweep(raw,ORDINARY,100,base)
        assert not rest and out==digits
        assert window(expand(raw,sub),rule,12,base)==window(expand(out,sub),rule,12,base)
    print(len(raws),'native ordinary normalizations and forward substitutions passed for base',base)


def run():
    corners={(0,0):1,(2,0):1,(0,2):1,(2,2):1}
    for rule,sub in [(SEVEN,(U,V)),(EIGHT,(times(X,corners),times(Y,corners)))]:
        base=sum(rule.values())
        assert plus(*sub)==rule
        for raw in [X,Y]:
            decoded,rest=decode(raw,12,rule,sub)
            print('base',base,'ordinary rows for',raw,*(row_text(decoded,n) for n in range(1,12)),
                  'mixed remainder cells',len(rest))
        observed=set()
        for w in product(range(base),repeat=3):
            raw={p:x for p,x in zip([(0,0),(1,0),(0,1)],w) if x}
            enc=window(expand(raw,sub),rule,2,base)
            observed.add(tuple(sorted(enc.items())))
            assert decode(enc,2,rule,sub)[0]==raw
        assert len(observed)==base**3
        print(len(observed),'of',base**3,'two-layer displays invert uniquely')
        rng=Random(728)
        for _ in range(48):
            a,b=[{(rng.randrange(4),rng.randrange(4)):rng.randrange(-7,8) for _ in range(6)}
                 for j in range(2)]
            depth=rng.randrange(3,8)
            u,v=[decode(r,depth,rule,sub)[0] for r in [a,b]]
            assert window(expand(u,sub),rule,depth,base)==window(a,rule,depth,base)
            for operation in [plus,times]:
                assert decode(operation(a,b),depth,rule,sub)[0]==window(operation(u,v),ORDINARY,depth,base)
        print('48 signed round trips, 48 additions and 48 multiplications passed')
        if len(argv)>1:
            native(argv[1],[scale(ONE,x) for x in (base,base+1,base**2,100,base**3)]+[
                {(rng.randrange(4),rng.randrange(4)):rng.randrange(1,16) for _ in range(8)}
                for _ in range(20)],rule,sub)
    assert decode(X,3)[0]=={(1,0):4,(2,0):2,(1,1):3}


if __name__=='__main__':
    run()
