"""Independent exact checks on rounding, inventory, the cubic gate and small boards."""
from itertools import product
from design import pair
from heat import close
from wild.check import route
from rays.check import close as meet


def cubic_targets(d,L):
    """Find t by marching integer thresholds upward once per L."""
    k = 0
    for excess in range(d+1):
        rhs = excess*L**2
        while (k+1)*L**2 + (k+1)**3 <= rhs:
            k += 1
        exact = k*L**2+k**3==rhs
        floor_half = k//2
        nearest = floor_half + int(k%2 and not exact)
        yield floor_half,nearest,exact and k%2==0


def test_design():
    tested = 0
    for L in [1,2,3,4,7,16,32,64,128,256]:
        choices = list(cubic_targets(160,L))
        live = {}
        for s in range(161):
            for a in range(s+1):
                b = s-a
                k,r,whole = choices[abs(a-b)]
                lo,hi = sorted((a,b))
                small = lo+(k if s%2 else r)
                expected = (s-s%2-small,small)
                before = (hi-k-int(not whole or s%2),lo+k)
                if b>a:
                    expected,before = expected[::-1],before[::-1]
                assert pair(a,b,L)==expected
                assert pair(b,a,L)==expected[::-1]
                assert s-sum(before) in (0,1)
                assert min(before)>=0 and all(x<=y for x,y in zip(before,expected))
                for prev in ((a-1,b),(a,b-1)):
                    if prev in live:
                        assert all(x<=y for x,y in zip(live[prev],before))
                live[a,b] = before
                tested += 1
    print(tested,'inverse-design integer splits, live floors and successor checks')


def test_cubic():
    for a,b in product(range(65),repeat=2):
        normal = (a+b)//2
        assert close(a,b,0)==(normal,normal)
    assert close(12,0,5)==(12,0) and close(12,4,5)==(9,7)
    for a,b in product(range(1,41),repeat=2):
        outputs = [meet(i,j,10**6) for i in range(a,43) for j in range(b,43)]
        assert tuple(map(min,zip(*outputs)))==(a-1,b-1)
    print('Ordinary split, strong cubic witness and 1600 independent reserve minima')


def test_masks():
    # Prefix scores by classical dynamic programming, comparing every output port.
    for word in product((0,1),repeat=12):
        mask = [word[i:i+4] for i in (0,4,8)]
        d = [[0]*5 for _ in range(4)]
        for i,j in product(range(1,4),range(1,5)):
            d[i][j] = max(d[i-1][j],d[i][j-1],d[i-1][j-1]+mask[i-1][j-1])
        east,north = route(mask)
        assert north==[d[3][j]-d[3][j-1] for j in range(1,5)]
        assert east==[1-d[i][4]+d[i-1][4] for i in range(1,4)]
    print('4096 masks checked against dynamic programming on both exits')


if __name__=='__main__':
    test_design()
    test_cubic()
    test_masks()
