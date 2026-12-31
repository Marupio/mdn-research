"""Classify minimum fourth-score reach at every packet size, allowing mixed layers."""
from math import gcd
from front import candidates, symmetric
from caps import heat, sites


def folded_minimum(packet, cap):
    """Count by complete multiset of absolute displacements. Test reflection last."""
    vals=sites(cap)
    stats={p:heat(*p,4)[1::2] for p in vals}
    def visit(i,rem,a,b,row):
        if not rem:
            if a==0 and b==0:
                yield row
            return
        for j in range(i,len(vals)):
            p=vals[j]
            u,v=stats[p]
            k=2 if p[1] else 1
            if rem>=k:
                yield from visit(j,rem-k,a+u*k,b+v*k,row+(p,)*k)
    return list(visit(0,packet,0,0,()))


def run():
    print('base, minimum reach, shortest rows, minimum symmetric reach, symmetric rows')
    for packet,reach,sym in [(4,28,28),(5,9,12),(6,7,10),(7,4,4),(8,5,5),
                            (9,5,8),(10,4,4),(11,5,6)]:
        rows=list(candidates(reach,packet))
        reflected=list(symmetric(sym,packet))
        assert rows and min(max(r)[0] for r in rows)==reach
        assert reflected and min(max(r)[0] for r in reflected)==sym
        assert {tuple(sorted((n,abs(d)) for n,d in r)) for r in reflected}==set(
            folded_minimum(packet,sym))
        print(packet,reach,len(rows),sym,len(reflected))
        if packet==10:
            assert all(gcd(10,r.count((1,1)),r.count((1,-1)))>1 for r in rows)
    for packet in range(12,19):
        row=next(symmetric(4,packet))
        assert len(row)==packet and all(sum(heat(n,d,5)[k] for n,d in row)==0 for k in range(5))
        print('layer-four seed',packet,row)


if __name__=='__main__':
    run()
