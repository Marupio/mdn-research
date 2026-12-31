"""Exact rational bounds on rescaled work. Run with stock Python 3.9+."""
from fractions import Fraction as F
from math import comb, factorial, lcm

WIDTH, TIME = F(1484, 1000), F(1626, 1000)
# Coefficients of 1, P2, P4, ..., P12. Each row also uses sign*t.
LOW = "0.74059 -0.55682 -0.6348 -0.36313 -0.079494 -0.00644216 -0.000155313"
HIGH = "-0.69792 0.48149 -0.27288 -0.047975 0.0091839 0.0012542 0.000034656"


def controls(sign, coefficients):
    """Convert g(WIDTH*x,TIME*y) to tensor Bernstein form on the unit square."""
    n = len(coefficients)-1
    powers = {(0, 1): sign*TIME}
    for k, c in enumerate(coefficients):
        for j in range(k+1):
            i = 2*(k-j)
            multiplier = factorial(2*k)//(2**j*factorial(j)*factorial(i))
            value = c*(-1)**j*multiplier*WIDTH**i*TIME**j
            powers[i, j] = powers.get((i, j), 0) + value
    return [[sum(value*F(comb(a, i)*comb(b, j), comb(2*n, i)*comb(n, j))
                 for (i, j), value in powers.items() if i <= a and j <= b)
             for b in range(n+1)] for a in range(2*n+1)]


def halve(line):
    """de Casteljau at 1/2, with common denominator enlarged by 2**degree."""
    left, right = [], []
    while line:
        left.append(line[0] << (len(line)-1))
        right.append(line[-1] << (len(line)-1))
        line = [a+b for a, b in zip(line, line[1:])]
    return left, right[::-1]


def positive_sum(grid, depth):
    """Sum positive coefficients at the final depth, skipping same-sign boxes."""
    low = min(map(min, grid))
    if low >= 0:
        shift = (len(grid)+len(grid[0]))*depth  # degrees + 2 for four children
        return sum(map(sum, grid)) << shift
    if max(map(max, grid)) <= 0:
        return 0
    if not depth:
        return sum(max(x, 0) for row in grid for x in row)
    total = 0
    for slab in zip(*(halve(row) for row in grid)):
        for part in zip(*(halve(col) for col in zip(*slab))):
            total += positive_sum(list(zip(*part)), depth-1)
    return total


def bound(sign, row, depth):
    """Outward bound on q, using E(g) <= integral max(g,0) on half the box."""
    c = list(map(F, row.split()))
    b = controls(sign, c)
    den = lcm(*(v.denominator for line in b for v in line))
    data = [[int(v*den) for v in line] for line in b]
    count = len(b)*len(b[0])
    scale = den*count << ((len(b)+len(b[0]))*depth)
    upper = WIDTH*TIME*F(positive_sum(data, depth), scale)
    return sign*(upper-c[0])/2


if __name__ == "__main__":
    # Integral of max(x - 1/2, 0) on the unit square is 1/8.
    for d in (1, 3, 5):
        assert positive_sum([[-1], [1]], d)*8 == 4 << (3*d)
    for depth in (3, 5, 7):
        lower, upper = bound(-1, LOW, depth), bound(1, HIGH, depth)
        print(f"{2**depth} intervals per axis, outward millionths:",
              lower*10**6//1, -((-upper*10**6)//1))
    assert lower > F(221841, 10**6) and upper < F(511312, 10**6)
