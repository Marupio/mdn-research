"""Finite forward MDN windows with exact overflow and an iterative reciprocal."""

from collections import defaultdict
from math import gcd


def sites(dimension, degree):
    """Yield nonnegative positions whose coordinates sum to the given degree."""
    if dimension == 1:
        yield (degree,)
        return
    for first in range(degree + 1):
        for tail in sites(dimension - 1, degree - first):
            yield (first, *tail)


def add(left, right, factor=1):
    """Add a signed multiple of a finite grid."""
    answer = dict(left)
    for pos, digit in right.items():
        answer[pos] = answer.get(pos, 0) + factor * digit
    return {pos: digit for pos, digit in answer.items() if digit}


def multiply(left, right):
    """Multiply complete finite grids by convolution."""
    answer = defaultdict(int)
    for p, x in left.items():
        for q, y in right.items():
            answer[tuple(i+j for i, j in zip(p, q))] += x*y
    return {pos: digit for pos, digit in answer.items() if digit}


def sweep(grid, base, dimension, depth):
    """Normalize layers below depth; return their digits and all remaining raw terms."""
    if base < 2 or dimension < 1 or depth < 1:
        raise ValueError("require base >= 2, and positive dimension and depth")
    if any(len(p) != dimension or min(p) < 0 for p in grid):
        raise ValueError("the window starts at the origin and extends forward")
    rest = defaultdict(int, grid)
    digits = {}
    for degree in range(depth):
        for pos in sites(dimension, degree):
            carry, digit = divmod(rest.pop(pos, 0), base)
            if digit:
                digits[pos] = digit
            if carry:
                for axis in range(dimension):
                    neighbour = list(pos)
                    neighbour[axis] += 1
                    rest[tuple(neighbour)] += carry
    return digits, {pos: val for pos, val in rest.items() if val}


def reciprocal(denominator, base, dimension, depth):
    """Lift an inverse through successive windows and certify its full finite residual."""
    if depth < 1 or base < 2 or dimension < 1:
        raise ValueError("require base >= 2, and positive dimension and depth")
    origin = (0,) * dimension
    first = denominator.get(origin, 0)
    if gcd(first, base) != 1:
        raise ValueError("origin digit must be coprime to the base")
    one = {origin: 1}
    q = {origin: pow(first, -1, base)}
    known = 1
    while known < depth:
        known = min(2*known, depth)
        error = add(one, multiply(denominator, q), -1)
        next_q = add(q, multiply(q, error))
        q, _ = sweep(next_q, base, dimension, known)
    error = add(one, multiply(denominator, q), -1)
    inside, frontier = sweep(error, base, dimension, depth)
    if inside:
        raise ArithmeticError("reciprocal failed its window certificate")
    return q, frontier


def example():
    """Print the settled digits of one third, retaining its exact residual."""
    for depth in (1, 2, 3, 4):
        q, frontier = reciprocal({(0, 0, 0): 3}, 10, 3, depth)
        rows = [[q.get(p, 0) for p in sites(3, n)] for n in range(depth)]
        print(f"depth {depth}, digit layers {rows}, residual {sorted(frontier.items())}")


if __name__ == "__main__":
    example()
