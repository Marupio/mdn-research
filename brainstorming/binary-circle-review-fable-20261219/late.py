import random
from grid import *
from angle import arctan, rand_t   # reruns angle.py checks on import

random.seed(3)
n = 9
def first_diff(a, b):
    d = [sum(c) for c in set(a) ^ set(b)]
    return min(d) if d else None

# B against twice the angle grid, for turns whose angle starts on layer k
for k in (1, 2, 3):
    worst = set()
    for _ in range(60):
        t = {c: 1 for c in cells(n) if sum(c) >= k and random.random() < 0.5}
        t[(k, 0)] = 1
        H = arctan(t, n)
        B = point(t, n)[1]
        worst.add(first_diff(B, add(H, H, n)))
    print(f'angle starts on layer {k}: B first differs from twice the angle grid on layer', sorted(worst, key=lambda v: (v is None, v)))

# divisible by two <=> every layer holds an even number of ones
n = 5
doubles = {key(add(g, g, n), n) for g in everything(n - 1)}
even = {key(g, n) for g in everything(n) if all(sum(v for c, v in g.items() if sum(c) == k) % 2 == 0 for k in range(n))}
print('depth 5: twice-a-grid windows', len(doubles), ' even-on-every-layer windows', len(even), ' same set:', doubles == even)
