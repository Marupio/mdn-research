"""Walk within a fixed band. Count by residues, independent of the departure method."""

from collections import defaultdict
from math import pi, sin
from chance import candidates, total
from chain import polynomial


def allowed(residues, r):
    """Decide the low chart coefficients at full span, for v2(N) = r."""
    if residues[0] % 2 == 0:
        return False
    # The final two counts complete the even and odd sums. Their choices do
    # not affect coefficients 0..r-2, and the last constraints follow by sum.
    p = polynomial({(j, r-j): v for j, v in enumerate(residues)})
    return all(a % (1 << r) == 0 for i, a in p.items() if i <= r-2)


def strip(r, last):
    """Stream exact full-span totals when N runs over odd multiples of 2^r."""
    mod = 2**max(1, r-2)
    # State records endpoint, visited extremes and first r-1 visit residues.
    state = {(i, i==0, i==r, tuple(int(i==j) for j in range(r-1))):
             (1, [int(i==j) for j in range(r+1)]) for i in range(r+1)}
    for n in range(2, last+1):
        following = defaultdict(lambda: [0, [0]*(r+1)])
        for (x, low, high, a), (count, visits) in state.items():
            for y in (x-1, x+1):
                if not 0 <= y <= r:
                    continue
                b = a
                if y < r-1:
                    b = a[:y] + ((a[y]+1)%mod,) + a[y+1:]
                entry = following[y, low or y==0, high or y==r, b]
                entry[0] += count
                for j, v in enumerate(visits):
                    entry[1][j] += v
                entry[1][y] += count
        state = following
        if n & -n == 1 << r:
            full = good = 0
            hist = [0]*(r+1)
            for (_, low, high, a), (count, visits) in state.items():
                if low and high:
                    full += count
                    if allowed(a, r):
                        good += count
                        for j, v in enumerate(visits):
                            hist[j] += v
            assert sum(hist) == good*n
            yield n, full, good, [x/(n*good) for x in hist]


def four_levels(n):
    """Exact full-span and successful counts for four heights by Fibonacci numbers."""
    assert n & -n == 8
    f = [0, 1]
    for _ in range(n+1):
        f.append(f[-1]+f[-2])
    all_strings = f[n+2]
    full = 2*(all_strings-2*2**(n//2)+1)
    correction = (1, -1, 0)[(n//2)%3]
    good = (all_strings-2*f[n//2+1]+correction)//2
    return full, good


if __name__ == "__main__":
    for r, last in [(2, 132), (3, 520), (4, 528)]:
        print("span", r, "conditional fraction predicted", 2**(-1-(r-2)*(r-1)//2))
        for n, full, good, hist in strip(r, last):
            if r == 3:
                assert four_levels(n) == (full, good)
            if n == 1 << r:
                assert good == sum(total(c) for c in candidates(r, r, 0))
            if n in (1 << r, 3 << r, last):
                print(n, "links", f"{good/full:.10f}", [round(x, 6) for x in hist])
        print("limit", [round(2/(r+2)*sin(pi*(j+1)/(r+2))**2, 6) for j in range(r+1)])
