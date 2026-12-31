"""Exact Pareto search through degree four. No a priori symmetry in the main search."""
from collections import defaultdict
from itertools import combinations_with_replacement
from caps import heat, sites


def candidates(reach, packet, degree=4):
    """Enumerate unordered multiset solutions by matching halves of a fixed split."""
    points=[(n,d) for n in range(1,reach+1) for d in range(-n,n+1,2)]
    scores={p:heat(*p,degree) for p in points}

    def partial(size):
        for row in combinations_with_replacement(points,size):
            yield tuple(map(sum,zip(*(scores[p] for p in row)))),row

    db=defaultdict(list)
    for s,left in partial(packet//2):
        db[s].append(left)
    for s,right in partial(packet-packet//2):
        for left in db.get(tuple(-x for x in s),()):
            if left[-1]<=right[0]:
                yield left+right


def symmetric(reach,packet):
    """Alternate search pairing equal displacements, testing squared sums directly."""
    shifts=[(n,d) for n,d in sites(reach) if d]
    centres=list(range(2,reach+1,2))
    for count in range(1,packet//2+1):
        middle=defaultdict(list)
        for row in combinations_with_replacement(centres,packet-2*count):
            middle[sum(row),3*sum(n*n for n in row)].append(row)
        for pairs in combinations_with_replacement(shifts,count):
            a=sum(2*(d*d-n) for n,d in pairs)
            b=sum(4*d**4-6*(d*d-n)**2 for n,d in pairs)
            for c in middle.get((a,b),()):
                yield tuple(sorted([(n,0) for n in c]+
                                   [(n,x) for n,d in pairs for x in (-d,d)]))


def run():
    for packet,reach,total in [(4,28,1),(5,9,2),(6,7,2),(7,4,3)]:
        rows=list(candidates(reach,packet))
        assert len(rows)==total and all(max(row)[0]==reach for row in rows)
        print('no symmetry required',packet,reach,len(rows))
        for row in rows:
            print('  ', row,'fifth score',sum(heat(n,d,5)[-1] for n,d in row))
    for packet,reach in [(4,28),(5,12),(6,10),(7,4)]:
        rows=list(symmetric(reach,packet))
        assert len(rows)==1 and max(rows[0])[0]==reach
        print('symmetric',packet,reach,rows[0])
    for packet,reach in [(5,12),(6,10),(7,4)]:
        rows=list(candidates(reach,packet,5))
        print('through degree 5',packet,reach,len(rows))
        assert rows==list(symmetric(reach,packet))


if __name__=='__main__':
    run()
