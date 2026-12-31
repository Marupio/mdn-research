"""Independent exact settlement for checking the binary bounds and prior-result dictionary.

Uses finite dictionaries indexed by x only on each incoming diagonal. Zero entries are
absent. Input data consist only of an integer M. No author code or internet required.
"""
from math import comb
from sys import argv


def layers(M):
    """Yield complete incoming rows of a single pile until the frontier is empty."""
    row = {0:M}
    while row:
        a,b=min(row),max(row)
        assert b-a+1==len(row)
        yield [row[i] for i in range(a,b+1)]
        next_row = {}
        for i,v in row.items():
            if v>=2:
                next_row[i] = next_row.get(i,0)+v//2
                next_row[i+1] = next_row.get(i+1,0)+v//2
        row=next_row


def verify(M):
    """Test shape, detection, envelope, integer bounds, conservation and exact moment."""
    widths=[]
    predicted=[]
    total=0
    retained=0
    layer_sum=0
    sum_squares=0
    highest={}
    for t,A in enumerate(layers(M)):
        w=len(A)
        widths.append(w)
        q=[v//2 for v in A]
        assert A==A[::-1]
        assert (w+t)%2==1
        assert retained+sum(A)==M
        loss=sum(v%2 for v in A)
        retained+=loss
        layer_sum+=t*loss
        total+=sum(q)
        for j,v in enumerate(q):
            d=abs(2*j+1-w)
            sum_squares+=d*d*(A[j]%2)
            highest[d]=max(highest.get(d,0),v)
            assert 2*(d+1)*v<=M
        if t==0 and M%2:continue
        E=[A[j]-min(2*j+1,w-1) for j in range((w+1)//2)]
        assert min(E)>=0
        C=[(e+1)//2 for e in E]
        assert C==[q[j]-j for j in range(len(C))]
        flat=False
        for j in range(1,len(C)):
            gap=C[j]-C[j-1]
            assert gap==q[j]-q[j-1]-1
            assert gap>=0 and (gap==0 or not flat)
            flat=flat or gap==0
        if t:
            begins=tuple(A[:2]) in ((1,1),(1,2),(1,3))
            assert begins==(max(C)==0)
            if begins:predicted.append(t)
    assert retained==M and 2*total==layer_sum==sum_squares
    N,L=len(widths),max(widths)
    assert predicted==list(range(N-L+1,N))
    assert widths[N-L+1:]==list(range(L,1,-1))
    assert all(widths[t+2]==L for t,w in enumerate(widths) if w==L and t<N-L+1)
    # Test M/L^3 < 1/3 + 1/sqrt(5) without floating point.
    assert 5*max(0,3*M-L**3)**2 < 9*L**6
    R=L-2
    for a in range(R+1):
        b=R-a
        assert highest[a]>=comb(b+1,2)+1
        assert M>=(a+1)*(b*(b+1)+2)
        assert M>=2*a*(b*(b+1)+2)
    assert (2*L-3)**3<27*M
    assert 4*(L-1)**3<27*M
    assert 48*(N-2)**3<216*M*M
    assert M<=N*L
    assert M*(M-L)<=4*L*total<=2*L*M*(N-1)
    return N,L,total


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    upto,exp=map(int,argv[1:]) if len(argv)>1 else (512,18)
    for M in sorted(set(range(2,upto+1))|{2**i for i in range(1,exp+1)}):
        n,l,q=verify(M)
        if M & (M-1)==0:
            print('M N L Q',M,n,l,q)
    print('Passed 2..',upto,'and powers 2^1..2^',exp)


if __name__=='__main__':
    main()
