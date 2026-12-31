"""Check the constructive lower bound without materializing the exponential walk."""

from math import comb, cos, fsum, log, pi, sin
from chain import polynomial
from chance import routes


def edges(m, r):
    """One Pascal row plus packets rounded toward the positive sine eigenvector."""
    assert 2 <= r <= m
    theta = pi/(r+2)
    v = [sin((j+1)*theta) for j in range(r+1)]
    weights = [x*y for x, y in zip(v, v[1:])]
    total = fsum(weights)
    budget = 2**(m-r)-1
    ideal = [budget*w/total for w in weights]
    packets = [int(t) for t in ideal]
    left = budget-sum(packets)
    assert 0 <= left <= r
    fractions = [t-n for t, n in zip(ideal, packets)]
    for j in sorted(range(r), key=fractions.__getitem__, reverse=True)[:left]:
        packets[j] += 1
    return [comb(r-1, j)+(n << (r-1)) for j, n in enumerate(packets)]


def visits(flow):
    """Visits excluding the terminal repeat on a closed tour."""
    return [x+y for x, y in zip([0]+flow, flow+[0])]


def certify(c, m):
    """Exact integer test of the total, full endpoint polynomial and its order."""
    r = len(c)-1
    assert min(c)>0 and sum(c)==2**m and c[0]%2
    p = polynomial({(j, r-j): v for j, v in enumerate(c)})
    assert p[0] % 2**(r+1) == 2**r and all(x % 2**r == 0 for x in p.values())


def entropy(flow):
    """Shannon entropy per departure, with logs in base e."""
    c = visits(flow)
    n = sum(c)
    return fsum(-x/n*log(x/v) for x, v in
                [*zip(flow, c), *zip(flow, c[1:])])


if __name__ == "__main__":
    for m in range(2, 12):
        for r in range(2, m+1):
            b = edges(m, r)
            c = visits(b)
            certify(c, m)
            assert routes(c, 0, 1) > 0
            assert entropy(b) <= log(2*cos(pi/(r+2)))+1e-14
    print("55 small profiles have exact integer certificates and positive route counts")
    print("m span L1-to-sine-at-span scaled-deficit-at-span")
    for m in (32, 64, 128, 256):
        r = max(2, m - 5*(m.bit_length()-1))
        b = edges(m, r)
        c = visits(b)
        certify(c, m)
        target = [2/(r+2)*sin(pi*(j+1)/(r+2))**2 for j in range(r+1)]
        delta = sum(abs(t-x/2**m) for t, x in zip(target, c))
        print(m, r, f"{delta:.4g}", f"{2*r*r*(log(2)-entropy(b))/pi**2:.5f}")
