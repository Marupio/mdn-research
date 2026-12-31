"""Independent exact check of carry rules read as space-time stencils.

Coordinates: layer n = i + j, sideways label d = i - j.  A rule is a list of
(layer advance L, sideways shift D, whole counters w) with sum(w) = base.
Nothing here imports or copies the notebook code.
"""
import sys
from fractions import Fraction
from math import factorial
import numpy as np


def mirror(*half):
    out = []
    for L, D, w in half:
        out.append((L, D, w))
        if D:
            out.append((L, -D, w))
    return out


def row6(u, v, w, x):
    return mirror((1, 1, 1), (3, 3, 1), (3, 1, 1), (4, 2, 9), (5, 5, 1),
                  (6, 6, u), (6, 4, v), (6, 2, w), (6, 0, x))


RULES = {
    'binary':   [(1, 1, 1), (1, -1, 1)],
    'ftcs16':   mirror((12, 6, 1), (12, 0, 4)),          # 1 : 4 : 1, my own
    'A':        [r for r in row6(2, 1, 20, 18) if r[2]],
    'B':        [r for r in row6(1, 6, 9, 32) if r[2]],
    'C':        [r for r in row6(2, 0, 24, 12) if r[2]],
}


def heat(k, d, n):
    """H_0..H_k at integer (d, n) by H_{j+1} = d H_j - j n H_{j-1}."""
    h = [1, d]
    for j in range(1, k):
        h.append(d * h[j] - j * n * h[j - 1])
    return h[:k + 1]


def defects(rule, k=8, at=(0, 0)):
    """Change in sum of H_s for one group moved from `at`, s = 1..k."""
    d0, n0 = at
    b = sum(w for _, _, w in rule)
    base = heat(k, d0, n0)
    tot = [0] * (k + 1)
    for L, D, w in rule:
        for s, v in enumerate(heat(k, d0 + D, n0 + L)):
            tot[s] += w * v
    return [tot[s] - b * base[s] for s in range(1, k + 1)]


def settle(rule, M, kmax=8):
    b = sum(w for _, _, w in rule)
    J = max(L for L, _, _ in rule)
    W = int(6 * M ** (1 / 3)) + 40
    depth_cap = int(8 * M ** (2 / 3)) + 20 * J + 50
    size = 2 * W + 1
    grid = np.zeros((depth_cap + J + 1, size), dtype=np.int64)
    grid[0, W] = M
    Q = 0
    S = [0] * (kmax + 1)          # exact sums of digit * H_k(d, n)
    cells = 0
    last = 0
    maxd = 0
    absx = 0                       # sum of digit * |d|
    n = 0
    live = 0                       # last layer holding anything
    while n <= live:
        assert n < depth_cap, 'depth cap'
        row = grid[n]
        q = row // b
        a = row - b * q
        nz = np.nonzero(q)[0]
        if nz.size:
            assert nz[0] > 8 and nz[-1] < size - 9, 'width cap'
            Q += int(q.sum())
            for L, D, w in rule:
                tgt = grid[n + L]
                if D >= 0:
                    tgt[D:] += w * q[:size - D]
                else:
                    tgt[:D] += w * q[-D:]
            live = max(live, n + J)
        occ = np.nonzero(a)[0]
        if occ.size:
            last = n
            cells += occ.size
            for idx in occ:
                d = int(idx) - W
                v = int(a[idx])
                maxd = max(maxd, abs(d))
                absx += v * abs(d)
                for k, hv in enumerate(heat(kmax, d, n)):
                    S[k] += v * hv
        n += 1
    assert S[0] == M
    return dict(M=M, Q=Q, depth=last, width=maxd, cells=cells, S=S, absx=absx,
                b=b)


if __name__ == '__main__':
    for name, rule in RULES.items():
        b = sum(w for _, _, w in rule)
        print(name, 'base', b, 'defects at origin', defects(rule))
        for at in [(3, 7), (-5, 11), (40, 100)]:
            dd = defects(rule, at=at)
            print('   at', at, dd)
