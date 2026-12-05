"""Exact anchored MDN face restrictions and integral reconstruction using SymPy."""

from math import prod

from sympy import Poly, cancel, expand, sympify


def on_face(grid, axes, face, base):
    """Read a polynomial grid on the indicated face, eliminating its last surviving axis."""
    remaining = [x for x in axes if x != face]
    value = sympify(grid).subs(face, 0)
    return expand(value.subs(remaining[-1], base - sum(remaining[:-1])))


def integer_polynomial(value, variables):
    """Decide membership in the integer polynomial ring of the live coordinates."""
    numerator, denominator = cancel(value).as_numer_denom()
    if denominator != 1:
        return False
    if not variables:
        return bool(numerator.is_Integer)
    return numerator.is_polynomial(*variables) and all(
        c.is_Integer for c in Poly(numerator, *variables).coeffs()
    )


def glue_faces(readings, axes, base):
    """Lift compatible face readings to one anchored grid, raising on inconsistent data."""
    if len(axes) < 2 or len(axes) != len(readings):
        raise ValueError("supply one reading for every face, in dimension at least two")
    lift = 0
    for i, face in enumerate(axes):
        live = [x for x in axes if x != face][:-1]
        target = on_face(readings[i], axes, face, base)
        if not integer_polynomial(target, live):
            raise ValueError("face reading must be an integer polynomial in its live directions")
        difference = target - on_face(lift, axes, face, base)
        prior = prod(axes[:i])
        quotient = cancel(difference / on_face(prior, axes, face, base))
        if not integer_polynomial(quotient, live):
            raise ValueError(f"incompatible reading on face {face}")
        lift = expand(lift + prior * quotient)
    return lift


def hidden_part(grid, lift, axes, base):
    """Return the grid translated into the interior, after subtracting a matching lift."""
    last = base - sum(axes[:-1])
    difference = expand((sympify(grid) - lift).subs(axes[-1], last))
    diagonal = prod(axes[:-1]) * last
    result = cancel(difference / diagonal)
    if not integer_polynomial(result, axes[:-1]):
        raise ValueError("the proposed lift has different face readings")
    return result
