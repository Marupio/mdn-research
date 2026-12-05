"""Canonical displays of one-fraxis decimal streams, and their exact formula.

A fraction a/q entered on the X fraxis is a stack of cascades, one per
decimal place. This module carries such a grid into the fixed digit set
low..low+base-1 and, separately, predicts every digit from two ingredients:
the long-division remainders of a/q and the cascade's binomial coefficients
modulo q. Only integer digits, positions and the three-cell carry are used.
No value is assigned to either positional shift.

Cells below the unity line are addressed by (place, row): the cell
(x, y) = (-place-row, row) lies on the anti-diagonal of decimal place
`place`, `row` cells above the X axis.
"""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from math import ceil, comb, gcd

BASE = 10
LOW = -4


def canonical(grid, base=BASE, low=LOW):
    """Sweep anti-diagonals upward, leaving digits in low..low+base-1."""
    pending = defaultdict(int)
    for position, value in grid.items():
        if value:
            pending[position] = value
    result = {}
    if not pending:
        return result
    diagonal = min(x + y for x, y in pending)
    while pending:
        for position in [p for p in pending if p[0] + p[1] == diagonal]:
            value = pending.pop(position)
            carry = (value - low) // base
            digit = value - base * carry
            if digit:
                result[position] = digit
            if carry:
                x, y = position
                pending[(x + 1, y)] += carry
                pending[(x, y + 1)] += carry
        for position in [p for p in pending if pending[p] == 0]:
            del pending[position]
        diagonal += 1
    return result


def cascade_coefficient(place, row):
    """Raw X-fraxis coefficient of a unit digit: (-1)^row C(place-1+row, row)."""
    return (-1) ** row * comb(place - 1 + row, row)


def x_fraction(digits, terms):
    """Raw grid of 0.d1 d2 ... on the X fraxis with `terms` cells per cascade."""
    grid = defaultdict(int)
    for place, digit in enumerate(digits, start=1):
        if digit:
            for row in range(terms):
                grid[(-place - row, row)] += digit * cascade_coefficient(place, row)
    return {position: value for position, value in grid.items() if value}


def decimal_digits(numerator, denominator, places, base=BASE):
    """First `places` base-`base` digits of numerator/denominator in [0, 1)."""
    if not 0 <= numerator < denominator:
        raise ValueError("Need 0 <= numerator < denominator")
    digits = []
    remainder = numerator
    for _ in range(places):
        remainder *= base
        digits.append(remainder // denominator)
        remainder %= denominator
    return digits


def remainder(numerator, denominator, steps, base=BASE):
    """Long-division remainder after `steps` digits: numerator*base^steps mod q."""
    return numerator * pow(base, steps, denominator) % denominator


def residual_bounds(base=BASE, low=LOW):
    """Closed interval containing every carry residual of a bounded display."""
    upper = Fraction(-low, base - 2)
    lower = Fraction(-(low + base - 1), base - 2)
    return lower, upper


def window_remainder(value, denominator, base=BASE, low=LOW):
    """True when a row-0 remainder leaves two admissible carry residuals."""
    lower, upper = residual_bounds(base, low)
    high = Fraction(-value, denominator) % 1
    return lower <= high <= upper and lower <= high - 1 <= upper


def row_zero_resolves(numerator, denominator, place, base=BASE, low=LOW):
    """False when every later row-0 cell is two-way, as for 0.555... in base ten."""
    value = remainder(numerator, denominator, place - 1, base)
    for _ in range(denominator + 1):
        if not window_remainder(value, denominator, base, low):
            return True
        value = value * base % denominator
    return False


@lru_cache(maxsize=None)
def residual(numerator, denominator, place, row, base=BASE, low=LOW):
    """Carry residual of the limit display at (place, row), as a Fraction.

    The integer carry out of a cell equals the exact share
    cascade_coefficient * remainder / denominator plus this residual. The
    residual is fixed modulo 1 by that share; the bounds leave one candidate,
    or two when the share's fractional part falls in a narrow window, and the
    two cells feeding this one then decide.
    """
    if row < 0:
        return Fraction(0)
    share = Fraction(cascade_coefficient(place, row)
                     * remainder(numerator, denominator, place - 1, base), denominator)
    if row == 0:
        # With zero carry at the cutoff, finite shifted tails approach from below.
        # This fixes the branch even when the limiting shifted tail is an integer.
        carry = ceil(share - Fraction(low, base - 1)) - 1
        return carry - share
    high = -share % 1
    lower, upper = residual_bounds(base, low)
    candidates = [c for c in (high, high - 1) if lower <= c <= upper]
    if len(candidates) == 1:
        return candidates[0]
    incoming = (residual(numerator, denominator, place + 1, row, base, low)
                + residual(numerator, denominator, place + 1, row - 1, base, low))
    for candidate in candidates:
        if low <= incoming - base * candidate <= low + base - 1:
            return candidate
    raise ArithmeticError("No admissible carry residual")


def predicted_digit(numerator, denominator, place, row, base=BASE, low=LOW):
    """Digit of the limit display of numerator/denominator at (place, row)."""
    value = (residual(numerator, denominator, place + 1, row, base, low)
             + residual(numerator, denominator, place + 1, row - 1, base, low)
             - base * residual(numerator, denominator, place, row, base, low))
    if value.denominator != 1:
        raise ArithmeticError("Predicted digit is not an integer")
    return int(value)


def centred_mod3(value):
    """Representative of value modulo 3 in -1, 0, 1."""
    return (value + 1) % 3 - 1


def thirds_digit(place, row, numerator=1):
    """Closed form for 1/3 and 2/3 in base ten with digits -4..5.

    With u, w the centred residues modulo 3 of the two cascade coefficients
    feeding the cell, the digit of 1/3 is (10*rho(u+w) - u - w)/3.
    """
    if numerator not in (1, 2):
        raise ValueError("Numerator must be 1 or 2")
    u = centred_mod3(cascade_coefficient(place + 1, row))
    w = centred_mod3(cascade_coefficient(place + 1, row - 1)) if row else 0
    digit = (10 * centred_mod3(u + w) - u - w) // 3
    return digit if numerator == 1 else -digit


def multiplicative_order(base, modulus):
    """Length of the repeating block of 1/modulus in the given base."""
    if gcd(base, modulus) != 1:
        raise ValueError("Base and modulus must be coprime")
    if modulus == 1:
        return 1
    order, power = 1, base % modulus
    while power != 1:
        power = power * base % modulus
        order += 1
    return order


def row_period_bound(prime, row, base=BASE):
    """Proved period of rows 0..row for a fraction with prime denominator."""
    power = 1
    while power <= row:
        power *= prime
    order = multiplicative_order(base, prime)
    return order * power // gcd(order, power)


def minimal_period(sequence):
    """Least p with sequence[i] == sequence[i+p] throughout, if p <= len/2."""
    for period in range(1, len(sequence) // 2 + 1):
        if all(sequence[i] == sequence[i + period] for i in range(len(sequence) - period)):
            return period
    return None


def safe_cell(place, row, places, terms):
    """True when a `places`-digit, `terms`-deep entry of a third shows the limit digit.

    Sufficient condition from the proof: the truncation shift of the cell and
    of both cells feeding it stays below 1/24.
    """
    return (row < terms and 1 <= place < places
            and comb(place + row, row) * 10 ** (place + 2) < 10 ** places)
