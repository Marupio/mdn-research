"""Finite checks on the growth and termination arguments in ranks two and three."""
from collections import Counter
from fractions import Fraction
from heapq import heappush, heappop
from math import gcd
from random import Random
from rules import EIGHT, TWENTY_FOUR, FOUR


def step(u,v):
    return tuple(x+y for x,y in zip(u,v))


def advance(raw,weights):
    """Sparse layer sweep in any rank. Return all nonzero quotients and digits."""
    b=sum(weights.values())
    data=Counter(raw)
    queue=[]
    moves={}
    digits={}
    for p in data:
        heappush(queue,(sum(p),p))
    while queue:
        n,x=heappop(queue)
        assert n<100000
        q,d=divmod(data.pop(x),b)
        if d:
            digits[x]=d
        if not q:
            continue
        moves[x]=q
        for s,w in weights.items():
            y=step(x,s)
            if y not in data:
                heappush(queue,(sum(y),y))
            data[y]+=q*w
    assert sum(raw.values())==sum(digits.values()) and not data
    assert sum(sum(x)*v for x,v in digits.items())-sum(sum(x)*v for x,v in raw.items())==(
        sum(moves.values())*sum(sum(s)*w for s,w in weights.items()))
    return moves,digits


def simultaneous(raw,weights):
    """Independent synchronous toppling without a layer order."""
    data=Counter(raw)
    trace=Counter()
    for _ in range(5000):
        active={x:c//sum(weights.values()) for x,c in data.items() if c>=sum(weights.values())}
        if not active:
            return dict(trace),dict(+data)
        trace.update(active)
        for x,k in active.items():
            for s,w in weights.items():
                data[x]-=k*w
                data[tuple(map(sum,zip(x,s)))]+=k*w
    raise AssertionError('unexpected activity after 5000 rounds')


def projections(weights):
    """Possibly redundant centred integer labels restricted to the support plane."""
    total=sum(sum(s)*w for s,w in weights.items())
    for j in range(len(next(iter(weights)))):
        mean=sum(s[j]*w for s,w in weights.items())
        c=gcd(*(total*s[j]-mean*sum(s) for s in weights))
        if c:
            yield j,total,mean,c


def project(x,label):
    j,t,m,c=label
    value=t*x[j]-sum(x)*m
    assert value%c==0
    return value//c


def check_ramp(v):
    """Repair a corner as in the width proof, then check the repeated barrier."""
    b=sum(v.values())
    assert sum(k*w for k,w in v.items())==0 and min(v)<0<max(v)
    size=max(map(abs,v))
    c=Counter()
    for t in range(-size, size+1):
        c[t]=sum(w*max(0,t+k) for k,w in v.items())-b*max(0,t)
    assert min(c.values())>=0
    chips=sum(c.values())
    growth=Counter()
    active=[j for j in c if c[j]>=b]
    while active:
        j=active.pop()
        n=c[j]//b
        if not n:
            continue
        growth[j]+=n
        assert growth[j]<100000
        c[j]-=b*n
        for k,w in v.items():
            c[j-k]+=n*w
            if c[j-k]>=b:
                active.append(j-k)
    assert min(c.values())>=0 and max(c.values())<b and sum(c.values())==chips
    span=max(c)-min(c)+1
    def W(t):
        return sum(max(0,i)+growth[i] for i in range(t,min(c)-1,-span))
    for t in range(min(c)-2*size, max(c)+3*span):
        result=sum(w*W(t+k) for k,w in v.items())-b*W(t)
        assert 0<=result<b
        assert W(t)>=max(t,0)**2//(2*span)
    return sum(growth.values())


def point_bound(weights,moves,M,cap):
    """Propagate real-valued arrivals as rationals, independent of the integer sweep."""
    b=sum(weights.values())
    by_layer=[Counter() for _ in range(cap+1)]
    zero=(0,)*len(next(iter(weights)))
    by_layer[0][zero]=Fraction(M,b)
    for n,row in enumerate(by_layer):
        for x,q in row.items():
            assert 0<=q-moves.get(x,0)<n+1
            for s,w in weights.items():
                if n+sum(s)<=cap:
                    by_layer[n+sum(s)][step(x,s)]+=q*w/b


def run():
    # Include self-loops in the sideways projection, drift, periodic sublattices,
    # a rank-two rule in three coordinates, and full rank three.
    tests=[('binary',{(1,0):1,(0,1):1}),('eight',EIGHT),('24',TWENTY_FOUR),
           ('four',FOUR),('drift',{(1,0):1,(0,1):3}),('skips',{(1,0):1,(0,2):2,(1,1):3}),
           ('periodic',{(2,0):1,(0,4):1}),('rank2in3',{(1,0,1):1,(0,1,1):2}),
           ('rank3',{(1,0,0):1,(0,1,0):1,(0,0,1):1}),
           ('skew3',{(1,0,0):2,(0,2,0):1,(0,0,1):1,(1,1,0):2})]
    rand=Random(1907)
    print('rule input depth max_side group_moves firing_cells occupied_cells')
    for name,w in tests:
        zero=(0,)*len(next(iter(w)))
        labels=list(projections(w))
        for label in labels:
            v=Counter()
            for s,n in w.items():
                v[project(s,label)]+=n
            for sign in [-1,1]:
                check_ramp({sign*k:x for k,x in v.items()})
        for _ in range(8):
            raw={tuple(rand.randrange(4) for _ in zero):rand.randrange(1,120) for _ in range(3)}
            assert advance(raw,w)==simultaneous(raw,w)
        for M in (256,4096,65536):
            moves,digits=advance({zero:M},w)
            point_bound(w,moves,M,18)
            n=max(map(sum,digits))
            widths=[max(abs(project(x,label)) for x in digits) for label in labels]
            print(name,M,n,max(widths),sum(moves.values()),len(moves),len(digits),flush=True)
    print('80 synchronous comparisons and 30 rational walk comparisons passed')
    for shifts in ({1:1,2:1},{2:3,5:1,7:2},{3:2}):
        row=Counter({i:sum(w for j,w in shifts.items() if j>i) for i in range(max(shifts))})
        for i in range(60):
            assert row.pop(i)==sum(shifts.values())
            row.update({i+j:w for j,w in shifts.items()})
            assert min(row)==i+1 and sum(row.values())==sum(j*w for j,w in shifts.items())
    print('3 collinear travelling inputs, 60 exact translations each')


if __name__=='__main__':
    run()
