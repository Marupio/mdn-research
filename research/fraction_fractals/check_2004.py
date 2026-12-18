"""Finite check for page 11 of the companion notes to The Rest of the Number.

Numerical transcriptions of the MDN1 division of unity by three, 24 July 2004.
Each row below is one column x=-1, ..., -16, listed from y=0 upwards.
All remaining cells in the saved 32 by 32 arrays are zero. No claim about the
cause of the discrepancy at the finite boundary follows from this check.
"""

from fractals import canonical, thirds_digit

ORIGINAL = (
    (4,),
    (-7, -3),
    (4, 3, 3),
    (-7, 0, 0, -4),
    (4, 7, 0, 7, 3),
    (-7, -6, -6, -3, -3, -3),
    (4, 0, 0, 4, 0, 0, 4),
    (-7, -3, 0, -7, -3, 0, -7, -3),
    (4, 3, 3, 3, 3, 3, 3, 3, 3),
    (-7, 0, 0, 0, 0, 0, 0, 0, 0, -4),
    (4, 7, 0, 0, 0, 0, 0, 0, 0, 7, 3),
    (-7, -6, -6, 0, 0, 0, 0, 0, 0, -4, -3, -3),
    (4, 0, 0, 7, 0, 0, 0, 0, 0, 7, 0, 0, 4),
    (-7, -3, 0, -4, -7, 0, 0, 0, 0, -4, -7, 0, -7, -3),
    (4, 3, 3, 6, 6, 6, -1, 0, 0, 7, 6, 6, 3, 3, 3),
    (-9, 0, 0, 3, 0, -2, 3, -1, 0, -6, -2, -3, -6, -2, -3, -4),
)

FORCED_CARRIES = (
    (3,),
    (3, -3),
    (3, -7, 4),
    (3, 0, 0, -3),
    (3, -3, 0, -3, 3),
    (3, -7, 4, -3, 7, -4),
    (3, 0, 0, -6, 0, 0, 3),
    (3, -3, 0, -6, 7, 0, 3, -3),
    (3, -7, 4, -7, 4, -7, 4, -7, 4),
    (3, 0, 0, 0, 0, 0, 0, 0, 0, -3),
    (3, -3, 0, 0, 0, 0, 0, 0, 0, -3, 3),
    (3, -7, 4, 0, 0, 0, 0, 0, 0, -3, 7, -4),
    (3, 0, 0, -3, 0, 0, 0, 0, 0, -3, 0, 0, 3),
    (3, -3, 0, -3, 3, 0, 0, 0, 0, -3, 3, 0, 3, -3),
    (3, -7, 4, -3, 7, -4, 0, 0, 0, -3, 6, -4, 3, -7, 3),
    (1, -1, 0, -7, 1, -2, 3, -1, 0, -6, 8, -4, 4, -3, 7, -5),
)


def grid(columns):
    """Map signed column entries to their integer positions, dropping only zeros."""
    return {(-n, y): v for n, col in enumerate(columns, 1) for y, v in enumerate(col) if v}


def main():
    """Check the carry-equivalent saves and isolate the non-equivalent edge term."""
    original = grid(ORIGINAL)
    forced = grid(FORCED_CARRIES)
    assert sum(original.get(p, 0) != forced.get(p, 0)
               for p in original.keys() | forced.keys()) == 72
    assert canonical(original) == canonical(forced)
    quotient = {(-n, y): thirds_digit(n-y, y) for n in range(1, 17) for y in range(n)}
    assert all((p in original) == bool(d) for p, d in quotient.items() if p[0] >= -9)
    carried = canonical(original)
    assert all(carried.get(p, 0) == d for p, d in quotient.items() if p[0] >= -14)
    difference = {p: original.get(p, 0) - d for p, d in quotient.items()}
    edge = (-2,-1,0,0,0,-2,0,-1,0,-3,-2,-3,-3,-2,-3,-1)
    assert canonical(difference) == {(-16, y): v for y, v in enumerate(edge) if v}
    print("72 changed cells, equal carried saves. Residual at x = -16 only.", edge)


if __name__ == "__main__":
    main()
