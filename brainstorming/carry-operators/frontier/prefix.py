"""Check decimal designs with a fixed first layer and exact arithmetic conversions."""
from math import gcd
from random import Random
from sys import argv
from front import candidates, symmetric
from errors import SINGLE
from certificates import direct
from rules import ORDINARY, TWENTY_FOUR, plus, scale, times, reflected
from translate import X, Y, ONE, decode, window, expand, native

A=reflected((1,1,1),(2,2,1),(2,0,1),(3,3,1),(6,0,1),(8,2,1))
B=reflected((1,1,1),(3,3,1),(4,2,2),(4,0,1),(8,0,1))


def folded(rule):
    return tuple(sorted((i+j,i-j) for (i,j),count in rule.items() for _ in range(count)))


def scores(rule):
    return [sum(w*direct(i+j,i-j,k) for (i,j),w in rule.items()) for k in range(1,9)]


def check(rule,depth,path):
    """Retain X and use the remaining pattern for the ordinary up step."""
    sub=(X,plus(rule,scale(X,-1)))
    base=sum(rule.values())
    assert sub[1].get((1,0),0)==0 and sub[1].get((0,1))==1
    rng=Random(1991)
    samples=[scale(ONE,x) for x in (base,base+1,base**2,base**2+1,base**3)]
    for _ in range(12):
        a,b=[{(rng.randrange(3),rng.randrange(3)):rng.randrange(-9,10) for _ in range(4)}
             for j in range(2)]
        u,v=[decode(grid,depth,rule,sub)[0] for grid in (a,b)]
        assert window(expand(u,sub),rule,depth,base)==window(a,rule,depth,base)
        for op in (plus,times):
            assert decode(op(a,b),depth,rule,sub)[0]==window(op(u,v),ORDINARY,depth,base)
        samples.append({p:abs(c) for p,c in a.items() if c})
    print('base',base,'scores through 8',scores(rule),'signed checks passed at depth',depth)
    if path and base==10:
        native(path,samples,rule,sub)


def run():
    for reach in (4,5,6):
        rows=list(candidates(reach,10))
        possible=[r for r in rows if gcd(10,r.count((1,1)),r.count((1,-1)))==1]
        fixed=[r for r in rows if r.count((1,1))==r.count((1,-1))==1]
        print('decimal reach',reach,'all, convertible, first layer fixed',len(rows),len(possible),len(fixed))
    valid=[r for r in symmetric(8,10) if r.count((1,1))==1]
    assert sorted(valid)==sorted([folded(A),folded(B)])
    assert scores(A)[:6]==[0]*5+[1656] and scores(B)[:6]==[0]*5+[-3864]
    combined=plus(scale(A,7),scale(B,3))
    assert scores(combined)[:7]==[0]*7
    print('7A + 3B',sum(combined.values()),'scores',scores(combined))
    path=argv[1] if len(argv)>1 else None
    for rule in (A,B,TWENTY_FOUR,*SINGLE.values()):
        check(rule,5,path)


if __name__=='__main__':
    run()
