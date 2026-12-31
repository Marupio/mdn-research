"""Check Fable's decimal idempotent candidates and the binary sweep of twelve."""

from pathlib import Path
import sys

from sympy import Poly, ZZ, symbols

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.forward_completion.windows import add, multiply, sweep


U, V, Y = symbols("U V Y")


def residual(grid):
    """Compute every cell of t² − t before applying carries."""
    return add(multiply(grid, grid), grid, -1)


def carry_class(grid, shifts, radix):
    """Eliminate the last shift and return the full polynomial in the others."""
    raw = Poly.from_dict(grid, shifts, domain=ZZ).as_expr()
    reduced = raw.subs(shifts[-1], radix - sum(shifts[:-1]))
    return Poly(reduced, *shifts[:-1], domain=ZZ)


def check_decimal():
    """Test the two orders of carrying twelve, then each proposed candidate."""
    origin = {(0, 0): 12}
    settled, edge = sweep(origin, 10, 2, 1)
    twelve = add(settled, edge)
    assert twelve == {(0, 0): 2, (1, 0): 1, (0, 1): 1}
    old_digits, old_edge = sweep(residual({(0,): 12}), 10, 1, 2)
    assert add(old_digits, old_edge) == {(0,): 2, (1,): 3, (2,): 1}
    digits, edge = sweep(residual(origin), 10, 2, 2)
    expected = {(0, 0): 2, (1, 0): 3, (0, 1): 3,
                (2, 0): 1, (1, 1): 2, (0, 2): 1}
    assert residual(twelve) == add(digits, edge) == expected
    assert carry_class(expected, (U, V), 10).as_expr() == 132
    print("A. Both orders give the embedded old residual, cell for cell:", expected)

    candidates = [
        ("B", {(1, 0): 1}, {(2, 0): 1, (1, 0): -1}, U**2 - U),
        ("C", {(0, 0): 6, (1, 0): 7, (0, 1): 7},
         {(2, 0): 57, (1, 1): 114, (0, 2): 57}, 5700),
        ("C'", {(0, 0): 6, (1, 0): 7, (0, 1): -3},
         {(2, 0): 57, (1, 1): -37, (0, 2): 6}, 100*U**2 - 490*U + 600),
    ]
    for label, grid, expected_cells, expected_class in candidates:
        raw = residual(grid)
        if label == "B":
            assert raw == expected_cells
        else:
            digits, edge = sweep(raw, 10, 2, 2)
            assert not digits and edge == expected_cells
        reduced = carry_class(raw, (U, V), 10)
        assert reduced.as_expr() == expected_class
        readings = [reduced.eval(i) for i in (0, 1, 2)]
        print(f"{label}. Residual {expected_cells}, V-free {reduced.as_expr()}, readings {readings}")

    for root in (0, 1):
        assert carry_class(residual({(0, 0): root}), (U, V), 10).is_zero


def check_binary():
    """Compare the original three-axis binary control at successive depths."""
    seed = {(0, 0, 0): 12}
    for depth in (1, 2, 3, 4):
        digits, edge = sweep(seed, 2, 3, depth)
        full = carry_class(residual(add(digits, edge)), (U, V, Y), 2)
        assert full.as_expr() == 132
        print(f"Binary depth {depth}: {len(digits)} settled sites, {len(edge)} boundary sites, residual {full.as_expr()}")
        if depth == 3:
            assert digits == {(2, 0, 0): 1, (0, 2, 0): 1, (0, 0, 2): 1}
            dropped = carry_class(residual(digits), (U, V, Y), 2)
            assert dropped.coeff_monomial(U**4) == 4
            print("Without the boundary at depth 3:", dropped.as_expr())


if __name__ == "__main__":
    check_decimal()
    check_binary()
