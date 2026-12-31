import sys, time
from fractions import Fraction
from math import factorial
from carry import RULES, settle, defects

names = sys.argv[2:] or list(RULES)
kmax = int(sys.argv[1])
for name in names:
    rule = RULES[name]
    b = sum(w for _, _, w in rule)
    lam = sum(L * w for L, _, w in rule)
    dfc = defects(rule)
    s = next(i + 1 for i, v in enumerate(dfc) if v)
    print(f'\n{name}: base {b}, first failed degree {s}, defect {dfc[s-1]}, layer advance per group {lam}')
    print(' M        Q          depth width  E(M)        ratio  2^s*8*Q1/Q2  odd sums   meanT      mean|x|   depth*h^2 width*h')
    prev = None
    for p in range(2, kmax + 1):
        M = 8 ** p
        t0 = time.time()
        r = settle(rule, M)
        S = r['S']
        hinv = 2 ** p
        # identities: first failed sum = defect * Q ; lower sums vanish ; layer sum = lam * Q
        assert all(S[k] == 0 for k in range(1, s)), S
        assert S[s] == dfc[s - 1] * r['Q']
        # sum of n*a = lam * Q  <=>  S2 = sum a(d^2 - n) = 0 gives sum a d^2 = sum a n
        errs = [abs(Fraction(S[k], M * hinv ** k * factorial(k))) for k in (4, 6, 8)]
        E = max(errs)
        which = (4, 6, 8)[errs.index(E)]
        sum_n = None
        meanT = Fraction(lam * r['Q'], M * hinv ** 2)
        meanx = Fraction(r['absx'], M * hinv)
        ratio = f'{float(prev[0]/E):7.3f}' if prev and E else '   -   '
        pred = f'{2**s*8*prev[1]/r["Q"]:7.3f}' if prev and r['Q'] else '   -   '
        odd = [S[k] for k in (1, 3, 5, 7)]
        print(f' {M:<8d} {r["Q"]:<10d} {r["depth"]:<5d} {r["width"]:<5d} {float(E):.5e} (H{which}) {ratio} {pred}   {"all 0" if not any(odd) else odd}   '
              f'{float(meanT):.6f} {float(meanx):.6f} {r["depth"]/hinv**2:.5f} {r["width"]/hinv:.4f}  [{time.time()-t0:.1f}s]', flush=True)
        prev = (E, r['Q']) if E else None
