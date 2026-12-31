"""Compare layer sweeps with stacked sheets and a deliberately merged height coordinate."""
from collections import Counter
from heapq import heappop,heappush
from stress import advance
from rules import ORDINARY, EIGHT


def slab(rule,lifts,seed,height):
    """Keep all arrivals in the slab and the complete outgoing top boundary."""
    zero=(0,)*(len(next(iter(rule)))+len(lifts))
    r=len(zero)-len(lifts)
    steps={p+(0,)*len(lifts):w for p,w in rule.items()}
    for k,w in enumerate(lifts):
        steps[tuple(int(i==r+k) for i in range(len(zero)))]=w
    b=sum(rule.values())
    pending={zero:seed}
    keys=[(0,zero)]
    arrivals={}
    top=Counter()
    while keys:
        n,x=heappop(keys)
        assert n<15000 and len(arrivals)<250000
        arrivals[x]=amount=pending.pop(x)
        if amount<b:
            continue
        for p,w in steps.items():
            y=tuple(a+c for a,c in zip(x,p))
            if sum(y[r:])>height:
                top[y]+=w*(amount//b)
            else:
                if y not in pending:
                    heappush(keys,(sum(y),y))
                pending[y]=pending.get(y,0)+w*(amount//b)
    return arrivals,top


def merged(arrivals,r):
    """Fold all lift coordinates into one only for the upper comparison."""
    output=Counter()
    for p,v in arrivals.items():
        output[p[:r]+(sum(p[r:]),)]+=v
    return output


def compare(rule,lifts,seed,height):
    r=len(next(iter(rule)))
    b=sum(rule.values())
    c=sum(lifts)
    raw={(0,)*r:seed}
    upper={}
    for k in range(height+1):
        quotients,digits=advance(raw,rule)
        for p in digits.keys()|quotients.keys():
            upper[p+(k,)]=digits.get(p,0)+b*quotients.get(p,0)
        raw={p:c*q for p,q in quotients.items()}
        assert sum(raw.values())<5000000
    actual,top=slab(rule,lifts,seed,height)
    assert merged(actual,r)<=Counter(upper)
    assert merged(top,r)<=Counter({p+(height+1,):v for p,v in raw.items()})
    if len(lifts)==1:
        assert actual==upper and sum(top.values())==sum(raw.values())
    else:
        thin,_=slab(rule,(1,),seed,height)
        for p,w in thin.items():
            assert actual[p+(0,)*(len(lifts)-1)]>=w
    print(r,b,lifts,seed,height,max(map(sum,actual)),max(map(sum,upper)),
          sum(top.values()),sum(raw.values()))


if __name__=='__main__':
    three={(1,0,0):1,(0,1,0):1,(0,0,1):1}
    print('within_rank base lifts seed ceiling last merged_last sent merged_sent')
    compare(ORDINARY,(1,),12,4)
    compare(three,(1,),162,2)
    compare(EIGHT,(1,),512,2)
    compare({(2,0):1,(0,2):1},(1,),12,3)
    compare(ORDINARY,(1,1),12,2)
    compare(three,(1,1),81,2)
    compare(EIGHT,(1,2),128,2)
