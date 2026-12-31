import random
from grid import *

random.seed(7)

def rand_t(n):
    return {c: 1 for c in cells(n) if c != (0, 0) and random.random() < 0.5}

def scale(a, num, den, n):
    """a * num / den with den odd."""
    return mul(mul(a, const(num, n), n), inv(const(den, n), n), n)

def arctan(t, n):
    out, p, t2, k = {}, dict(t), mul(t, t, n), 0
    while p:
        out = add(out, scale(p, (-1) ** k, 2 * k + 1, n), n)
        p = mul(p, t2, n); k += 1
    return out

def tadd(s, t, n):
    one = const(1, n)
    return mul(add(s, t, n), inv(sub(one, mul(s, t, n), n), n), n)

n = 9
ok = 0
for _ in range(200):
    s, t = rand_t(n), rand_t(n)
    # composing the two turns equals the recipe at the tangent sum
    p = turn(point(s, n), point(t, n), n)
    assert p == point(tadd(s, t, n), n)
    # and the arctangent turns tangent-sum into plain grid addition
    assert arctan(tadd(s, t, n), n) == add(arctan(s, n), arctan(t, n), n)
    ok += 1
print('depth', n, ': turn composition = tangent sum, and arctan(tangent sum) = sum of arctans, in', ok, 'random pairs')
t = {(1, 0): 1}
print('arctan of the single cell X, depth 9:', show(arctan(t, n), n))

# David's button: D = X^2 + XY, C = sqrt(1 - D^2) starting like +1
n = 10
one = const(1, n)
D = {(2, 0): 1, (1, 1): 1}
print('D equals 2X:', D == norm({(1, 0): 2}, n))
target = sub(one, mul(D, D, n), n)
# recipe: find t with 2t/(1+t^2) = D by fixed point t = D (1 + t^2) / 2 = X (1 + t^2)
t = {}
for _ in range(n + 2):
    t = mul({(1, 0): 1}, add(one, mul(t, t, n), n), n)
C, D2 = point(t, n)
assert D2 == D and add(mul(C, C, n), mul(D, D, n), n) == one
print('t for the 110 button:', show(t, 8))
print('C:', show(C, 8))
for start, name in (((one, {}), '(1,0)'), (({}, one), '(0,1)')):
    seen = [start]
    p = turn(start, (C, D), n)
    while p != start:
        seen.append(p); p = turn(p, (C, D), n)
    line = []
    for m in range(1, n + 1):
        r = {(key({c: v for c, v in a.items() if sum(c) < m}, m), key({c: v for c, v in b.items() if sum(c) < m}, m)) for a, b in seen}
        line.append(len(r))
    print('from', name, 'dots visited at depths 1..10:', line, '  dots available:', [2 ** (1 + m * (m - 1) // 2) for m in range(1, n + 1)])
