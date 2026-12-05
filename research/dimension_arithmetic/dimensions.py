"""Exact finite MDN arithmetic with labelled direction refinements (SymPy)."""

from math import gcd

import sympy as sp


def carry_form(number, axes, base=10):
    """Eliminate the last shift using one carry relation, in the fraction field."""
    if base < 2 or not axes or len(set(axes)) != len(axes):
        raise ValueError("supply at least one distinct shift and a base of at least two")
    number = sp.sympify(number)
    if not number.free_symbols.issubset(axes):
        raise ValueError("undeclared shift")
    reduced = sp.cancel(number.subs(axes[-1], base - sum(axes[:-1])))
    if not reduced.is_finite and reduced.has(sp.zoo, sp.oo, -sp.oo, sp.nan):
        raise ValueError("expression is undefined modulo the carry relation")
    return reduced


def split(number, coarse_axes, children):
    """Replace each old forward shift by a sum over its disjoint child shifts."""
    flat = [axis for group in children for axis in group]
    if len(children) != len(coarse_axes) or any(not group for group in children):
        raise ValueError("each source axis needs a nonempty group")
    if len(set(flat)) != len(flat) or len(set(coarse_axes)) != len(coarse_axes):
        raise ValueError("shifts may occur only once in each partition")
    return sp.sympify(number).xreplace(dict(zip(coarse_axes, map(sum, children))))


def independent_lifts(left, left_axes, right, right_axes):
    """Place two numbers on independently labelled axes, in row-major order."""
    fine = sp.symbols(f"h0:{len(left_axes) * len(right_axes)}", cls=sp.Dummy)
    width = len(right_axes)
    rows = [fine[start:start + width] for start in range(0, len(fine), width)]
    columns = [fine[column::width] for column in range(width)]
    return fine, split(left, left_axes, rows), split(right, right_axes, columns)


def coarsest_axes(number, axes, base=10):
    """Return the unique coarsest direction blocks of a finite Laurent class."""
    reduced = carry_form(number, axes, base)
    if not finite_on_axes(reduced, axes, base):
        raise ValueError("the number has no finite grid on the given axes")
    rational = sp.denom(reduced) != 1
    blocks = {}
    for axis in axes:
        derivative = sp.diff(reduced, axis)
        coefficient = sp.cancel(derivative) if rational else sp.expand(derivative)
        blocks.setdefault(coefficient, []).append(axis)
    return tuple(tuple(block) for block in blocks.values())


def finite_on_axes(number, axes, base=10):
    """Test whether a rational expression has a finite signed Laurent grid."""
    reduced = carry_form(number, axes, base)
    numerator, denominator = sp.fraction(reduced)
    if len(axes) == 1:
        if not reduced.is_Rational:
            raise ValueError("expected integer or rational coefficients")
        outstanding = int(denominator)
        common = gcd(outstanding, base)
        while common > 1:
            outstanding //= common
            common = gcd(outstanding, base)
        return outstanding == 1

    independent = axes[:-1]
    sp.Poly(numerator, *independent, domain=sp.ZZ)
    outstanding = sp.Poly(denominator, *independent, domain=sp.ZZ)
    for shift in (*independent, base - sum(independent)):
        factor = sp.Poly(shift, *independent, domain=sp.ZZ)
        while outstanding.total_degree():
            quotient, remainder = sp.div(outstanding, factor, domain=sp.ZZ)
            if not remainder.is_zero:
                break
            outstanding = quotient
    return outstanding.as_expr() in (1, -1)


if __name__ == "__main__":
    x, y = sp.symbols("X Y")
    u, v, w, z = sp.symbols("U V W Z")
    axes = (u, v, w, z)
    horizontal = u + v
    vertical = u + w
    for label, number in (("sum", horizontal + vertical), ("product", horizontal * vertical)):
        print(label, coarsest_axes(number, axes))
    fine, left, right = independent_lifts(x, (x, y), x, (x, y))
    finer, pair, third = independent_lifts(left * right, fine, x, (x, y))
    print("three independent binary shifts need", len(coarsest_axes(pair * third, finer)), "directions")
    print("backward step 1/(U+V) is finite on the four axes:", finite_on_axes(1 / horizontal, axes))
