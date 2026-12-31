"""Small integer checks on the block constructions. No giant cutoffs are formed."""

from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from math import comb
from check import franel


def balanced(a,b,c):
    """Signed count with a fixed number of X letters sent to Y."""
    lo = max(0, b-c, a-c)
    hi = min(a, b, a+b-c)
    return (-1)**(a+b+c)*sum(comb(a,j)*comb(c,b-j)*comb(b,c-a+j)
                              for j in range(lo,hi+1))


def origin(n,power):
    """Full small coefficient sum for Q_n raised to a given power."""
    return sum((-1)**(a+b+c)*comb(power,a)*comb(power,b)*comb(power,c)
               *balanced(a*n,b*n,c*n)
               for a,b,c in product(range(power+1),repeat=3))


def origin_two(n):
    """The expanded formula for the second origin count."""
    j = (-1)**n*sum(comb(n,k)*comb(2*n,k)*comb(2*n,n-k) for k in range(n+1))
    return 16-8*franel(n)+12*comb(2*n,n)-6*j+franel(2*n)


def cover_seven():
    """Evaluate all 84 positive triples directly at the six proposed multipliers."""
    top = (7,7,7)
    keep = set(combinations_with_replacement(range(1,8),3))
    for m in (3,4,7,12,13,17):
        remaining = set()
        for a,b,c in combinations_with_replacement(range(1,8),3):
            if balanced(m*a,m*b,m*c)%5:
                remaining.add((a,b,c))
        keep &= remaining
        assert top in keep
        print(f'm={m:2}, F(7m) mod 5 = {franel(7*m)%5},',
              f'{len(keep)-1} other triples still survive')
    assert keep == {top}
    assert franel(28)%5 == 2
    c = 3*comb(14,7)-2
    print('Seventh power predicted digits:',
          [next(x for x in range(0,10,2) if (3*x-c+u)%5 == 0) for u in (1,2)])


def bin_test(prime, indices):
    """Check for a forbidden base-five triple at one of the proposed positions."""
    for d in (0,1):
        for t in range(prime):
            a,b,c=sorted((x*(5*t+d)//prime)%5 for x in indices)
            if a+b<c or (a,b,c)==(2,2,2):
                assert balanced(a,b,c)%5 == 0
                return True
    return False


def paired_counts():
    """Independently check the separated-scale product by summing mixed words."""
    for m,mod in ((125,25),(128,8)):
        for r in (1,2):
            terms = [(4*i+m*j,(-1)**(i+j)*comb(r,i)*comb(r,j))
                     for i,j in product(range(r+1),repeat=2)]
            value = sum(u*v*w*balanced(a,b,c) for (a,u),(b,v),(c,w)
                        in product(terms,repeat=3))
            separate = origin(4,r)*origin(m,r)
            assert (value-separate)%mod == 0
            print(f'Paired 4 and {m}, power {r}: {value%mod} mod {mod}.')


def messages():
    """Check the selection of six terms and the two coincidence weights."""
    survivors = []
    for i,j,k in product(range(3),repeat=3):
        if all(balanced(q[i],q[j],q[k])%5 for q in [(2,0,2),(0,2,2)]):
            survivors.append((i,j,k))
    assert set(survivors) == set(permutations(range(3)))
    for a in (1,2,3):
        m = 5**(a-1)
        unit = comb(2*m,m)%(5*m)
        multiple = comb(6*m,3*m)%(5*m)
        residues = {pow(unit,i,5*m)*pow(multiple,j,5*m)%(5*m)
                    for i in range(4*m) for j in range(a+1)}
        assert len(residues) == 5*m
        print(f'Overlaps reach {len(residues)} residues modulo {5*m}.')
    for shared, expected in [(0,2),(25,4),(150,8),(775,6),(75,0)]:
        n,m = 2+shared,10+shared
        labels = [n,m,n+m]
        counts = Counter(tuple(sorted(t)) for t in product(labels,repeat=3))
        total = 10
        for (x,y,z), multiplicity in counts.items():
            sign = (-1)**sum(t!=n+m for t in (x,y,z))
            total += sign*multiplicity*balanced(x,y,z)
        assert total%10 == (3*expected)%10
        print(f'Base lengths {n}, {m}: mixed origin count mod 10 = {total%10}.')


def run():
    """Test modest powers, separated blocks, and the exceptional square digit."""
    for n in range(1,24):
        assert origin(n,1) == 4-franel(n)
        assert origin(n,2) == origin_two(n)
    assert [origin(n,1)%5 for n in (8,16)] == [2,2]
    assert [origin(n,2)%5 for n in (8,16)] == [2,0]
    print('Both origin formulas passed for n=1..23.')
    assert [franel(m)%25 for m in (5,10,15)] == [23,10,19]
    assert franel(32)%64 == 26
    for n in range(65):
        assert franel(n) == (-1)**n*sum(comb(n,j)**2*comb(2*j,n) for j in range(n+1))
    print('Five-adic generator, binary obstruction and binomial identity passed.')
    for p,a,j in [(2,3,5),(5,2,3)]:
        for low in range(4):
            assert (franel(low+p**j)-franel(low)*franel(p**j)) % (p**a) == 0
    print('Separated low/high blocks passed at moduli 8 and 25.')
    paired_counts()
    messages()
    cover_seven()
    for prime in (7,11,13,17,19,23,29,31,37,41):
        for indices in combinations_with_replacement(range(1,prime+1),3):
            if indices != (prime,prime,prime):
                assert bin_test(prime,indices)
    print('Forbidden digit step passed for all ten primes from 7 through 41.')


if __name__ == '__main__':
    run()
