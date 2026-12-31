"""Independent finite-horizon search over all arrival orders and possible stops."""

from fractions import Fraction


def targets(a, b, strength):
    """Return the ordered ideal output pair, the closure pair and safe floors."""
    s = a + b
    if not s:
        return (0, 0), (0, 0), (0, 0)
    big = Fraction(s, 2) + strength * Fraction(abs(a-b)**3, 2*s*s)
    small = s - big
    ideal = (big, small)
    floors = (int(big), int(small))
    if s % 2:
        # At an integral split the larger loses one before closure.
        closed = (s-1-int(small), int(small))
        safe = closed
    else:
        high = int(big + Fraction(1, 2))
        closed = (high, s-high)
        safe = floors
    if b > a:
        return ideal[::-1], closed[::-1], safe[::-1]
    return ideal, closed, safe


def solve(strength, horizon):
    """Compute largest irrevocable cumulative sends backwards on a triangle."""
    next_layer = {}
    peak = {}
    for s in range(horizon, -1, -1):
        layer = {}
        peak[s] = 0
        for a in range(s+1):
            ideal, closed, safe = targets(a, s-a, strength)
            assert min(closed) >= 0 and sum(closed) == s - s % 2
            bound = closed
            if next_layer:
                for child in (next_layer[a], next_layer[a+1]):
                    bound = tuple(map(min, bound, child[0]))
                    if strength <= Fraction(1, 5):
                        assert all(x < y for x, y in zip(ideal, child[1]))
                        assert all(x <= y for x, y in zip(safe, child[2]))
            if strength <= Fraction(1, 5):
                assert all(x <= y for x, y in zip(safe, bound))
                assert 0 <= s - sum(safe) <= 1
            layer[a] = (bound, ideal, safe)
            peak[s] = max(peak[s], s-sum(bound))
        next_layer = layer
    return peak


if __name__ == "__main__":
    lam = Fraction(1, 5)
    for pt in [(6, 0), (6, 1), (5, 0)]:
        print(pt, *targets(*pt, lam))
    assert targets(6, 0, lam)[1:] == ((4, 2), (3, 2))
    assert targets(6, 1, lam)[1:] == ((3, 3), (3, 3))
    assert targets(5, 0, lam)[1:] == ((2, 2), (2, 2))
    horizon = 160
    for strength in [0, Fraction(1, 7), lam, 1]:
        peak = solve(strength, horizon)
        print(strength, 'maximum storage', max(peak.values()))
        if strength <= lam:
            assert max(peak.values()) == 1
        else:
            for s in range(12, 121, 12):
                assert targets(s, s//3, 1)[1][0] == 3*s//4
                assert s//4 <= peak[s] <= s//4+2
            print('At prefix 120, peak', peak[120])
