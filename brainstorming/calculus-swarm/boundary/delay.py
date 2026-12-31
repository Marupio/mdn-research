"""Direct witness sweeps and a separate finite matrix audit of three faces."""
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from research.forward_completion.windows import sweep


def example(m):
    """Coefficient of omega in ((w^4+8w)^3)^m, w=X-omega Y."""
    grid = {}
    for j in range(3*m+1):
        k = 3*m+3*j
        scale = comb(3*m,j)*8**(3*m-j)
        for i in range(k+1):
            c = (0,1,-1)[i%3]*(-1)**i
            if c:
                grid[k-i,i,0] = scale*c*comb(k,i)
    return grid


def layers(m):
    n = 12*m
    lag = (m & -m).bit_length()
    depth = n+lag+1
    digits, tail = sweep(example(m),2,3,depth)
    assert all(sum(p) >= depth for p in tail)
    assert min(map(sum,digits)) == n
    edge = [p for p in digits if min(p)==0]
    assert min(map(sum,edge)) == n+lag
    return [sorted(p for p in digits if sum(p)==k) for k in range(n,depth)]


def all_faces(depth):
    """Generate 1 and both coefficient polynomials of w^j, on all three faces.

    For each face write the remaining variable pair as T and 2-T. Encode
    coefficient k with a factor 2^k to put every comparison modulo 2^depth.
    """
    yield {(face,0):1 for face in range(3)}
    for j in range(1,depth):
        for channel in range(2):
            c = [(1,0,-1),(0,1,-1)][channel]
            col = {(0,j): 2**j*c[0], (1,j): (-2)**j*c[j%3]}
            # w on Z face is (1+omega)X-2omega = -omega² X-2omega.
            for k in range(j+1):
                col[2,k] = (-2)**j*comb(j,k)*c[(j+k)%3]
            yield col


def matrix_audit(depth):
    # Sort pivots globally. Every column starts with its degree's power of 2.
    # Columns with new higher valuations must wait for other lower pivots.
    cols = list(all_faces(depth))
    mod = 2**depth
    cols = [{k:v%mod for k,v in col.items() if v%mod} for col in cols]
    bits = 0
    for level in range(depth):
        pending = []
        pivots = {}
        for col in cols:
            for i,row in pivots.items():
                if col.get(i):
                    a = col[i]
                    for k,v in row.items():
                        col[k] = (col.get(k,0)-a*v)%mod
            i = next((k for k,v in col.items() if v%2), None)
            if i is None:
                if col:
                    pending.append(col)
            else:
                inv = pow(col[i],-1,mod)
                pivots[i] = {k:(inv*v)%mod for k,v in col.items() if v}
        # Early even columns may still use a later pivot row.
        for col in pending:
            for i,row in pivots.items():
                if col.get(i):
                    a = col[i]
                    for k,v in row.items():
                        col[k] = (col.get(k,0)-a*v)%mod
        assert all(not col.get(i) for col in pending for i in pivots)
        bits += len(pivots)*(depth-level)
        cols = [{k:v//2 for k,v in col.items() if v} for col in pending]
        mod //= 2
    actual = depth*depth-bits
    predicted = sum((depth-r)//(12*2**(r-1)) for r in range(1,depth+1))
    assert actual == predicted,(depth,actual,predicted)
    return actual


if __name__ == '__main__':
    for m in (1,2,3,4,8):
        rows = layers(m)
        print("start",12*m,"(all digits, face digits)",[
            (len(row),sum(min(p)==0 for p in row)) for row in rows])
    for depth in range(1,55):
        bits = matrix_audit(depth)
        if depth in (12,13,24,25,26,37,51,54):
            print("depth",depth,"log2 ambiguity",bits)
