"""Count R=6, 24 or fewer counters using three eliminated cells and one score bound."""
from collections import Counter
from itertools import product
from math import factorial


def H(k,n,x):
    """Explicit coefficient form of the heat polynomials."""
    return sum(factorial(k)//(factorial(k-2*i)*factorial(i)*2**i)*x**(k-2*i)*(-n)**i
               for i in range(k//2+1))


def price(p):
    """Zero in a valid packet, positive at every destination except (6,2)."""
    return -sum(H(k,*p)*w for k,w in ((2,966),(4,168),(6,5)))//4


def folded_rows():
    """Enumerate complete absolute-displacement counts before assigning signs."""
    # Scores (H2,H4,H6). Three cheapest positions have identical price 64.
    # Of the other 12, one is a source and eleven consume price.
    all_cells=[(n,x) for n in range(1,7) for x in range(n,-1,-2)]
    cheap=[(1,1),(4,2),(5,1)]
    source=(6,2)
    assert all(price(p)==64 for p in cheap) and price(source)==-1007
    cells=sorted((p for p in all_cells if p not in cheap and p!=source),
                 key=price,reverse=True)
    assert min(map(price,cells))>64
    costs=list(map(price,cells))
    raw={}
    def fill(i,budget,left):
        if i==len(cells):
            if budget%64 or budget//64>left:
                return
            # Of the cheapest positions, only (5,1) contributes -4 to H2.
            a=sum(H(2,*p)*k for p,k in raw.items())
            c,rem=divmod(a,4)
            if rem or c<0:
                return
            b=sum(H(4,*p)*k for p,k in raw.items())
            total=budget//64
            t,rem=divmod(b+48*c-2*total,30)
            if rem or t<0 or c+t>total:
                return
            row={**raw,cheap[0]:total-c-t,cheap[1]:t,cheap[2]:c}
            assert all(sum(H(k,*p)*v for p,v in row.items())==0 for k in (2,4,6))
            yield {p:v for p,v in row.items() if v}
            return
        if costs[i]*left<budget:
            return
        for v in range(min(budget//costs[i],left)+1):
            raw[cells[i]]=v
            yield from fill(i+1,budget-v*costs[i],left-v)
        raw.pop(cells[i])
    for count in range(1,25):
        raw[source]=count
        yield from fill(0,count*1007,24-count)


def signs(row):
    """Expand the sign choices by summing contributions from one side."""
    pairs=[p for p in row if p[1]]
    for positive in product(*(range(row[p]+1) for p in pairs)):
        if all(sum(H(k,*p)*(2*v-row[p]) for p,v in zip(pairs,positive))==0
               for k in (1,3,5)):
            yield tuple(sorted((n, s*d) for (n,d),cnt in row.items()
                               for s in ([1]*cnt if d==0 else
                               [1]*positive[pairs.index((n,d))]+
                               [-1]*(cnt-positive[pairs.index((n,d))]))))


if __name__=='__main__':
    rows=list(folded_rows())
    answers=[s for row in rows for s in signs(row)]
    print('Independent folded sizes',sorted(Counter(sum(r.values()) for r in rows).items()))
    print('Complete oriented answers',len(answers),Counter(answers[0]))
    assert len(rows)==14 and len(answers)==1 and len(answers[0])==24
