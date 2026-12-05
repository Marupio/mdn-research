"""Exact checks for the row-1 prefix selection proof. Run with Python 3."""

from fractions import Fraction as F
from math import floor


def sweep(decimal):
    c, h = 0, 0
    rows = {}
    for s in reversed(range(len(decimal))):
        d = int(decimal[s])
        raw = -(s + 1) * d + h + c
        h = (raw + 4) // 10
        c = (d + c + 4) // 10
        rows[s] = c, h, raw - 10 * h
    return rows


def unrolled(decimal, s, rows):
    k = len(decimal)
    return sum(
        F(-(t + 1) * int(decimal[t]) + rows.get(t + 1, (0,))[0] + 4,
          10 ** (t - s + 1))
        for t in range(s, k)
    )


a, b = F(13587, 32000), F(3397, 8000)
for s in range(4):
    q = (s + 1) * 10 ** s
    n = floor(q * a)
    assert n + F(3, 8) <= q * a <= q * b <= n + F(1, 2)

for k in range(2, 9):
    for p in range(floor(10 ** k * a), floor(10 ** k * b) + 1):
        decimal = str(p).zfill(k)
        rows = sweep(decimal)
        assert rows[1][2] == (-4 if k == 2 else 5)
        assert rows.get(2, (0, 0))[1] == floor(unrolled(decimal, 2, rows))

for decimal in ('42', '424', '4245', '42459', '4246', '42462'):
    rows = sweep(decimal)
    print(decimal, 'c3,h3 =', rows.get(3, (0, 0))[:2],
          'c2,h2 =', rows.get(2, (0, 0))[:2], 'g1 =', rows[1][2])
