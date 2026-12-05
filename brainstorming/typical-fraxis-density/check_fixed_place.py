"""Exact finite X-fraxis checks for alpha = sqrt(2)-1, standard decimal display."""

from collections import Counter
from math import comb, isqrt


def prefix_digits(length):
    scale = 10**length
    numerator = isqrt(2 * scale**2) - scale
    return [int(digit) for digit in str(numerator).zfill(length)]


def finite_columns(length, rows):
    incoming = [0] * rows
    digits = prefix_digits(length)
    for place in range(length, 0, -1):
        outgoing = []
        displayed = []
        coefficient = 1
        for i in range(rows):
            value = coefficient * digits[place - 1] + incoming[i]
            if i:
                value += incoming[i - 1]
            carry, shifted_digit = divmod(value + 4, 10)
            outgoing.append(carry)
            displayed.append(shifted_digit - 4)
            coefficient = -coefficient * (place + i) // (i + 1)
        incoming = outgoing
        if place <= 2:
            yield place, displayed


def ambiguous(s, i):
    frequency = (-1 if i % 2 == 0 else 1) * 10**s * comb(s + i, s)
    t = 8 * frequency
    root = isqrt(2 * t**2)
    floor_scaled_phase = (root if t > 0 else -root - 1) - t
    return floor_scaled_phase % 8 == 3  # neither endpoint is irrational


def unresolved_rows(s, depth, rows):
    # A live path must be two-way at each level 1 through depth-1.
    live = [True] * rows
    for level in reversed(range(1, depth)):
        live = [
            ambiguous(s + level, i) and (live[i] or (i > 0 and live[i - 1]))
            for i in range(rows)
        ]
    return sum(live[i] or live[i - 1] for i in range(depth, rows))


if __name__ == "__main__":
    rows = 20000
    for length in (6, 12, 24):
        columns = dict(finite_columns(length, rows))
        assert set(columns[1][::2]) <= {3, 4, 5}
        assert set(columns[1][1::2]) <= {-4, 5}
        pairs = list(zip(columns[2], columns[2][1:]))
        assert all((a + b) % 10 not in {4, 5, 6} for a, b in pairs)
        counts = Counter(columns[2])
        print(f"K={length}, N={rows}, place 2 (-4..5):",
              [counts[d] for d in range(-4, 6)])
    for depth in (2, 3, 4, 5):
        count = unresolved_rows(1, depth, rows)
        print(f"D={depth}: {count}/{rows-depth} rows fail the path certificate")
