"""Exact certificates for mixed moments. No astronomical cutoffs are materialized."""
from functools import cache
from itertools import product
from math import comb, prod

COLUMNS = ((1,1),(2,2),(1,2),(2,1))
ALONE = ((1,0),(2,0),(0,1),(0,2))


@cache
def weight(a,b,c):
    """Signed balanced count, summing over the number of X letters going to Y."""
    return (-1)**(a+b+c)*sum(comb(a,k)*comb(b,c-a+k)*comb(c,b-k)
                             for k in range(max(0,a-c,b-c),min(a,b,a+b-c)+1))


def terms(r,s,scale):
    """Expand the ordered triples, including every sign, before any deletion."""
    labels = list(product(range(r+1),range(s+1)))
    table = []
    for triple in product(labels,repeat=3):
        coeff = prod((-1)**(i+j)*comb(r,i)*comb(s,j) for i,j in triple)
        weights = tuple(weight(*(scale*(i*x+j*y) for i,j in triple))
                        for x,y in COLUMNS+ALONE)
        table.append((coeff,weights,triple))
    return table


def survivor_table():
    """Print all classes with nonzero solitary weights for r=2,s=1."""
    totals = {}
    for coeff, weights, labels in terms(2,1,1):
        if all(k%5 for k in weights[4:]):
            key = (tuple(sorted(labels)), weights)
            totals[key] = totals.get(key,0)+coeff
    assert len(totals)==14
    for (labels,weights),coeff in sorted(totals.items()):
        print(' '.join(str(i)+str(j) for i,j in labels), coeff, weights)


def evaluate(expansion, counts, modulus):
    """Use all terms in a separated-column expansion at the given precision."""
    return sum(coeff*prod(pow(w,n,modulus) for w,n in zip(weights,counts))
               for coeff,weights,_ in expansion) % modulus


def test(a):
    """Test all attainable residues via direct expansions up to precision three."""
    p = 5**a
    h = 4*p//5
    size = 4*p
    scale = p//5
    beta = [comb((x+y)*scale,x*scale)%p for x,y in COLUMNS]
    omega = [(weight(x*scale,(2*x+y)*scale,(2*x+y)*scale) *
              pow(weight(x*scale,2*x*scale,2*x*scale),-1,p))%p for x,y in COLUMNS]
    log = {pow(beta[0],j,p):j for j in range(h)}
    assert len(log)==h
    g = log[beta[2]]
    if a==2:
        assert beta==[2,6,3,3] and omega==[14,8,2,5] and g==7
        assert omega[2]*pow(omega[0],-g,p)%p == 13
    print('precision',p,'binomials',beta,'ratios',omega)
    expansions = [terms(r,s,scale) for r,s in ((1,1),(2,1),(1,2))]
    found = set()
    for e,f in product(range(a,a+h),range(a+1)):
        c = a + (-g*(e+f)-a)%h
        d = h
        counts = (c,d,e,f,size-c-e,size-d-f,size-c-f,size-d-e)
        assert min(counts[4:]) >= a
        w = prod(pow(v,n,p) for v,n in zip(omega,counts)) % p
        # One full expansion per distinct target. No reduced-form assumption.
        if w in found:
            continue
        vals = [evaluate(table,counts,p) for table in expansions]
        assert vals == [16%p,(64-6*w)%p,64%p]
        found.add(w)
    assert found==set(range(p))
    print('full expansions verified',len(found),'targets')


def transposed():
    """Check the second construction with one overlap, in both orders."""
    table = terms(2,1,1)
    assert evaluate(table,(0,0,1,0,1,1,2,0),5)==3
    assert evaluate(table,(0,0,0,1,2,0,1,1),5)==0
    print('transposed pair: 3, 0 modulo five')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Checks require assertions')
    survivor_table()
    transposed()
    for precision in (1,2,3):
        test(precision)
