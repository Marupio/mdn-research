"""Produce and check minimum-reach certificates, not minimum packet costs."""
from json import dumps,loads
from math import factorial
from pathlib import Path
from sys import argv


def build():
    """Recover exact feasible rules and impossibility certificates at adjacent caps."""
    from caps import test
    # Candidate layer cutoffs seen in the exploratory phase-one sweep.
    for degree,reach in enumerate([4,6,9,12,14,18,21,24,27],start=2):
        m=degree*2
        row,_=test(reach,m)
        _,sep=test(reach-1,m)
        mass,cells=row
        yield [m,reach,mass,[[n,d,w] for (n,d),w in cells.items()],sep]


def direct(n,d,k):
    return sum(factorial(k)//(factorial(j)*factorial(k-2*j)*2**j)
               *(-n)**j*d**(k-2*j) for j in range(k//2+1))


def verify(certs):
    """Verify by raw integer sums, without using the solver or its heat recurrence."""
    for m,reach,mass,cells,sep in certs:
        assert all(1<=n<=reach and 0<=d<=n and (n-d)%2==0 and w>0 for n,d,w in cells)
        row=[(n,x,w) for n,d,w in cells for x in {d,-d}]
        assert sum(w for n,x,w in row)==mass
        for k in range(1,m+1):
            assert sum(w*direct(n,x,k) for n,x,w in row)==0
        assert len(sep)==1+m//2 and sep[0]>0
        for n in range(1,reach):
            for d in range(-n,n+1,2):
                assert sum(coeff*direct(n,d,2*j) for j,coeff in enumerate(sep))<=0
        print('verified through degree',m,'minimum reach',reach,'packet digits',len(str(mass)))


if __name__=='__main__':
    path=Path(__file__).with_name('reach.json')
    if '--build' in argv:
        rows=[]
        for r in build():
            verify([r])
            rows.append(r)
        path.write_text(dumps(rows,indent=2)+'\n')
    saved=loads(path.read_text())
    assert [r[0] for r in saved]==list(range(4,21,2))
    verify(saved)
    cells=[(1,1,2268),(9,1,26271),(9,3,10864),(9,5,10098),(9,9,675)]
    verify([(8,9,100352,cells,saved[2][-1])])
