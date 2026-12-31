"""Reproduce the finite examples and figure in the scaling note (Python 3.9+).

Run python3 -B reproduce.py. No dependencies. A row is a complete positive
arrival span with d = -(length-1), -(length-3), ..., length-1. A pair at
either edge can extend this span. Nothing enters from outside the quadrant.
"""

from fractions import Fraction


def arrivals(mass):
    """Generate every nonempty arrival row, with zero external inflow."""
    row = [mass]
    while any(row):
        yield row
        f = [x // 2 for x in row]
        row = [x + y for x, y in zip([0] + f, f + [0])]
        if row[0] == 0:
            row = row[1:-1]


def measure(h):
    """Use M=h^3, record L, N, Q and the unscaled firing row at t=1/4."""
    assert h % 4 == 0 and h > 0
    width = work = retained = moment = 0
    profile = {}
    for n, row in enumerate(arrivals(h**3)):
        assert row[0] > 0 and row == row[::-1] and (len(row)+n) % 2 == 1
        assert sum(row) + retained == h**3
        width = max(width, len(row))
        if n == h*h//4:
            profile = {2*i+1-len(row): v//2 for i, v in enumerate(row)}
        left = sum(v % 2 for v in row)
        retained += left
        moment += n * left
        work += (sum(row) - left)//2
    assert retained == h**3 and moment == 2*work and profile
    return width, n+1, work, profile


def sample(h, profile, z):
    """Only aligned samples on the nonnegative half-row are compared."""
    d = h*z
    assert d.denominator == 1 and d % 2 == 0
    return Fraction(profile.get(int(d), 0), h*h)


def main():
    if not __debug__:
        raise RuntimeError('Please enable assertions')
    assert list(arrivals(8)) == [[8], [4,4], [2,4,2], [1,3,3,1], [1,2,1], [1,1]]
    levels = (8, 16, 32, 64, 128, 256)
    rows = {h: measure(h) for h in levels}
    print('H M L N Q L/H N/H^2 Q/H^5 max_gap_to_256')
    for h in levels:
        width, count, work, profile = rows[h]
        gap = max(abs(sample(h, profile, z) - sample(256, rows[256][3], z))
                  for z in (Fraction(d, h) for d in range(0, 2*h+1, 2)))
        print(h, h**3, width, count, work, f'{width/h:.6f}',
              f'{count/h**2:.6f}', f'{work/h**5:.6f}', f'{float(gap):.8f}')
    print('z  H=8  H=16  H=32  H=64  H=128  H=256')
    for d in range(0, 2*256+1, 2):
        z = Fraction(d, 256)
        values = [str(float(sample(h, rows[h][3], z))) if (h*z) % 2 == 0
                  else '-' for h in levels]
        print(float(z), *values)


if __name__ == '__main__':
    main()
