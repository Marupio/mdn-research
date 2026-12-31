"""Reconstruct the shortest stencils by solving for two unknown landing layers."""
from itertools import combinations_with_replacement, product


def times(d,cap):
    return range(abs(d) or 2,cap+1,2)


def solutions(count,cap):
    """Sort sideways distances. Fix middle times and solve for the two extremes."""
    found=set()
    for left in combinations_with_replacement(range(-cap,cap+1),count-1):
        end=-sum(left)
        if not left[-1]<=end<=cap or end==left[0]:
            continue
        ds=left+(end,)
        total=sum(d*d for d in ds)
        if total>count*cap or total%12:
            continue
        first=ds[0]
        moment=sum(d**3 for d in ds)//3
        shape=sum(2*d**4 for d in ds)
        for t in product(*(times(d,cap) for d in ds[1:-1])):
            leftover=total-sum(t)
            if leftover<abs(first)+end or leftover>2*cap:
                continue
            weight=moment-sum(d*n for d,n in zip(ds[1:-1],t))
            last,rem=divmod(weight-first*leftover,end-first)
            if rem or last not in times(end,cap) or leftover-last not in times(first,cap):
                continue
            ns=(leftover-last,)+t+(last,)
            if sum(3*(d*d-n)**2 for d,n in zip(ds,ns))==shape:
                found.add(tuple(sorted(zip(ns,ds))))
    return found


if __name__=='__main__':
    for count,cap in [(4,28),(5,12),(6,10),(7,4)]:
        valid=solutions(count,cap)
        fifth={row for row in valid if sum(d**5-10*n*d**3+15*n*n*d for n,d in row)==0}
        first=min(max(row)[0] for row in valid)
        print(count,'through layer',cap,'all',len(valid),'first reach',first,'through fifth',len(fifth))
        from front import candidates
        assert valid==set(candidates(cap,count,4))
        assert fifth==set(candidates(cap,count,5))
