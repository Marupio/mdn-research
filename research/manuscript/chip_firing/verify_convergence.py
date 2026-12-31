"""Finite checks and an eightfold comparison for the proposed scaling limit.

Run with python3 -B verify_convergence.py. No third-party packages are needed.
Uses the complete arrival rows from verify_width. Only the illustrative signed
probes extend beyond the physical quadrant. Their parents are evaluated exactly.
"""

from math import comb

from verify_width import layers


def probe(n, d, j, slope_twice, b, m):
    """Evaluate a signed quadratic on the parity grid, using integer arithmetic."""
    assert (n + d) % 2 == 0
    return b + m*d + j*d*(d-1)//2 + slope_twice*((n+d)//2)


def check_probes():
    """Exercise both exact time slopes, including negative curvature and odd sums."""
    count = 0
    for j in range(-8, 9):
        for slope_twice in (j-1, j):
            for b, m in ((-17, 3), (10, 0), (26, -7)):
                for n in range(1, 17):
                    for d in range(-16 + n % 2, 17, 2):
                        left = probe(n-1, d-1, j, slope_twice, b, m)
                        right = probe(n-1, d+1, j, slope_twice, b, m)
                        current = probe(n, d, j, slope_twice, b, m)
                        assert left + right - 2*current == j - slope_twice
                        assert (left + right)//2 == current
                        count += 1
    return count


def check_kernel(mass):
    """Check both heat bounds even outside the occupied span, through extinction."""
    row_number = -1
    for row_number, row in enumerate(layers(mass)):
        radius = len(row)-1
        for k in range(row_number+1):
            d = 2*k-row_number
            value = row[(d+radius)//2]//2 if abs(d) <= radius else 0
            gap = (mass//2)*comb(row_number, k) - (value << row_number)
            assert 0 <= gap*2 <= row_number << row_number
    n = row_number+1
    # The first empty row needs only the largest binomial coefficient.
    assert 2*(mass//2)*comb(n, n//2) <= n << n


def measure(mass):
    """Return widest arrival row, number of arrival rows and total pair firings."""
    width = duration = work = 0
    for row in layers(mass):
        width = max(width, len(row))
        duration += 1
        work += sum(a//2 for a in row)
    return width, duration, work


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("Each pair of chips sends one right and one up. Start with eight chips.")
    print("Arrivals by diagonal", list(layers(8)))
    assert measure(8) == (4, 6, 15)
    print("Signed quadratic updates checked", check_probes())
    for mass in range(1, 129):
        check_kernel(mass)
    print("Heat bounds checked at masses 1 to 128")
    print("Multiply the pile by eight. Each column divides the new count by the old.")
    print("     M ->     8M      width      rows     firings")
    old = measure(8)
    for mass in (8, 64, 512, 4096, 32768):
        new = measure(8*mass)
        ratios = [a/b for a, b in zip(new, old)]
        print(f"{mass:6} -> {8*mass:6}", *(f"{r:10.5f}" for r in ratios))
        old = new
    print("Proposed limits           2         4          32")
    print("Finite comparisons cannot prove convergence.")


if __name__ == "__main__":
    main()
