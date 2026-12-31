import sys
from grid import *

X2, XY = (2, 0), (1, 1)
# hand example: t = X
n = 5
A, B = point({(1, 0): 1}, n)
one = const(1, n)
print('t = X at depth 5   A:', show(A, n), '  B:', show(B, n))
print('A^2 + B^2 == 1:', add(mul(A, A, n), mul(B, B, n), n) == one)
print('2X as digits   :', show(norm({(1, 0): 2}, n), n))
print('-1 as digits   :', show(const(-1, n), n))

for n in range(1, 6):
    one = const(1, n)
    allg = list(everything(n))
    sq = {}
    for g in allg:
        sq.setdefault(key(mul(g, g, n), n), []).append(g)
    raw = []
    for a in allg:
        want = key(sub(one, mul(a, a, n), n), n)
        raw += [(a, b) for b in sq.get(want, [])]
    # recipe image, with the four quarter turns
    img = set()
    quarter = [(const(1, n), {}), ({}, const(1, n)), (const(-1, n), {}), ({}, const(-1, n))]
    ts = list(everything(n - 1, unity=0)) if n > 1 else [{}]
    for t in ts:
        p = point(t, n)
        for qt in quarter:
            r = turn(p, qt, n)
            img.add((key(r[0], n), key(r[1], n)))
    rawkeys = {(key(a, n), key(b, n)) for a, b in raw}
    print(f'depth {n}: window solutions {len(raw):6d}   recipe points {len(img):6d}   grids t {len(ts):5d}   recipe subset of solutions: {img <= rawkeys}')
    globals()[f'raw{n}'] = raw; globals()[f'img{n}'] = img

# which window solutions survive? restrict depth-5 solutions to shallower windows
def restrict(g, n):
    return {c: v for c, v in g.items() if c[0] + c[1] < n}
for n in range(1, 5):
    for deeper in range(n + 1, 6):
        r = {(key(restrict(a, n), n), key(restrict(b, n), n)) for a, b in globals()[f'raw{deeper}']}
        print(f'depth {n}: restrictions of depth-{deeper} window solutions {len(r):5d}   equal to recipe points: {r == globals()[f"img{n}"]}')
