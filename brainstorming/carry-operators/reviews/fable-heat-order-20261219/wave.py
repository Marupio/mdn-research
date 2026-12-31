"""A test the notebook did not tabulate: a non-polynomial backward-heat
solution f(x,t) = cos(kx) exp(k^2 t / 2).  Average over the finished digits
minus f(0,0) = 1.  Also the plain mean layer time, which is not a heat test."""
import sys, time
from collections import deque
import numpy as np
from carry import RULES, defects

LD = np.longdouble


def run(rule, M, k):
    b = sum(w for _, _, w in rule)
    J = max(L for L, _, _ in rule)
    h = LD(M) ** (LD(-1) / 3)
    W = int(7 * M ** (1 / 3)) + 60
    size = 2 * W + 1
    rows = deque(np.zeros(size, dtype=np.int64) for _ in range(J + 1))
    rows[0][W] = M
    cosx = np.cos(LD(k) * h * (np.arange(size) - W).astype(LD))
    Q = 0; acc = LD(0); n = 0; live = 0; sum_n = 0
    while n <= live:
        row = rows.popleft(); rows.append(np.zeros(size, dtype=np.int64))
        q = row // b; a = row - b * q
        qs = int(q.sum())
        if qs:
            assert q[:10].sum() == 0 and q[-10:].sum() == 0
            Q += qs
            for L, D, w in rule:
                tgt = rows[L - 1]
                if D >= 0: tgt[D:] += w * q[:size - D]
                else: tgt[:D] += w * q[-D:]
            live = n + J
        nz = np.nonzero(a)[0]
        if nz.size:
            sum_n += n * int(a.sum())
            acc += np.exp(LD(k) ** 2 * h * h * n / 2) * (a[nz].astype(LD) * cosx[nz]).sum()
        n += 1
    return Q, float(acc / M - 1), float(sum_n * h * h / M)


k = float(sys.argv[1]); pmax = int(sys.argv[2])
for name in sys.argv[3:]:
    rule = RULES[name]
    dfc = defects(rule); s = next(i + 1 for i, v in enumerate(dfc) if v)
    print(f'\n{name}: first failed degree {s}; predicts factor {2**(s-2)} per halving')
    pe = pt = None
    for p in range(4, pmax + 1):
        M = 8 ** p
        Q, err, mt = run(rule, M, k)
        print(f'  M=8^{p:<2d} cos-wave error {err:+.6e}  ratio ' + (f'{pe/err:8.3f}' if pe else '    -   ')
              + f'   mean layer time {mt:.7f}  change ' + (f'{mt-pt:+.2e}' if pt else '   -'), flush=True)
        pe, pt = err, mt
