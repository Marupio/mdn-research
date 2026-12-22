"""Compare the two-face formula with direct differentiation on a monomial basis."""
from math import factorial
from itertools import product

# Pairs represent 1,t coordinates with t²=t−1. They are weights, not MDN axes.
HEX = [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]


def observed(f,d):
    """Read a corner from endpoint and adjacent factorial-weighted field coefficients."""
    row = [(0,-1),(1,1),(1,-1),(d+1,1),(d+1,-1),(d+2,-1)]
    powers = [0,0,1,d,d-1,d]
    return tuple(sum(sign*f[i]*HEX[p%6][k] for (i,sign),p in zip(row,powers))
                 for k in (0,1))


def direct(i,j):
    """Differentiate Y^i Z^j, then take the two factorial readings."""
    out = [0,0]
    for a,b,c in [(i-2,j,-i*(i-1)),(i-1,j-1,i*j),(i,j-2,-j*(j-1))]:
        if c:
            for h in (0,1):
                out[h] += c*factorial(a)*factorial(b)*HEX[a%6][h]
    return tuple(out)


if __name__=='__main__':
    count = 0
    for i,j in product(range(18),repeat=2):
        if i+j<2:
            continue
        f = [0]*(i+j+1)
        f[i] = factorial(i)*factorial(j)
        assert observed(f,i+j-2)==direct(i,j)
        count += 1
    print(count, "two-face comparisons including the overlapping endpoints passed.")
