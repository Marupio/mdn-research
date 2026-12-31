"""Larger runs: move count, mean scaled layer time, mean |x|, extent and a
coarse mass profile over scaled layer time.  Rolling rows, exact int64."""
import sys, time
from collections import deque
import numpy as np
from carry import RULES, defects


def settle_light(rule, M, bins=10, tmax=None):
    b = sum(w for _, _, w in rule)
    J = max(L for L, _, _ in rule)
    h = M ** (-1 / 3)
    W = int(7 * M ** (1 / 3)) + 60
    size = 2 * W + 1
    rows = deque(np.zeros(size, dtype=np.int64) for _ in range(J + 1))
    rows[0][W] = M
    dabs = np.abs(np.arange(size) - W)
    Q = 0; sum_n = 0; sum_abs = 0; last = 0; maxd = 0; cells = 0
    prof = np.zeros(bins, dtype=np.int64)
    n = 0; live = 0
    while n <= live:
        row = rows.popleft()
        rows.append(np.zeros(size, dtype=np.int64))
        q = row // b
        a = row - b * q
        qs = int(q.sum())
        if qs:
            assert q[:10].sum() == 0 and q[-10:].sum() == 0, 'width cap'
            Q += qs
            for L, D, w in rule:
                tgt = rows[L - 1]
                if D >= 0:
                    tgt[D:] += w * q[:size - D]
                else:
                    tgt[:D] += w * q[-D:]
            live = n + J
        s = int(a.sum())
        if s:
            last = n
            sum_n += n * s
            sum_abs += int((a * dabs).sum())
            nz = np.nonzero(a)[0]
            cells += nz.size
            maxd = max(maxd, int(dabs[nz].max()))
            if tmax:
                k = min(bins - 1, int(n * h * h / tmax * bins))
                prof[k] += s
        n += 1
    return dict(Q=Q, sum_n=sum_n, sum_abs=sum_abs, depth=last, width=maxd,
                cells=cells, prof=prof / M, b=b)


if __name__ == '__main__':
    pmax = int(sys.argv[1]); mult = int(sys.argv[2]); tmaxs = {'binary': 1.45, 'ftcs16': 5.8}
    for name in sys.argv[3:]:
        rule = RULES[name]
        lam = sum(L * w for L, _, w in rule)
        dfc = defects(rule); s = next(i + 1 for i, v in enumerate(dfc) if v)
        print(f'\n{name}  (seed = {mult} * 8^p)   first failed degree {s}')
        prev = None
        for p in range(3, pmax + 1):
            M = mult * 8 ** p
            h = M ** (-1 / 3)
            t0 = time.time()
            r = settle_light(rule, M, tmax=tmaxs.get(name, 0.075))
            assert lam * r['Q'] == r['sum_n']
            meanT = r['sum_n'] * h * h / M
            meanx = r['sum_abs'] * h / M
            line = (f' p={p:<2d} M={M:<11d} Q={r["Q"]:<14d} 8^(s/3+1)*Q1/Q2='
                    + (f'{2**s*8*prev/r["Q"]:8.4f}' if prev else '    -   ')
                    + f'  meanT={meanT:.7f} mean|x|={meanx:.7f} depth*h^2={r["depth"]*h*h:.6f} width*h={r["width"]*h:.5f}'
                    + f' fill={M/r["cells"]/(r["b"]-1):.4f}'
                    + '  prof=' + ' '.join(f'{v:.4f}' for v in r['prof']) + f'  [{time.time()-t0:.0f}s]')
            print(line, flush=True)
            prev = r['Q']
