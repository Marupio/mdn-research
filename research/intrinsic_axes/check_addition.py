"""Check additive recovery and finite positive carries against independent polynomial evaluations."""

from itertools import combinations_with_replacement, product
from math import prod


def monomial_values(cell, points):
    """Evaluate a cell at every point of the integer interpolation grid."""
    return tuple(prod(x**a for x, a in zip(point, cell)) for point in points)


def check(base, dimension, degree, tokens):
    """Enumerate all positive displays within the degree and token cutoffs."""
    cells = [p for p in product(range(degree+1), repeat=dimension) if sum(p) <= degree]
    points = [(*p, base-sum(p)) for p in product(range(degree+1), repeat=dimension-1)]
    values = [monomial_values(cell, points) for cell in cells]
    interior = [k for k, cell in enumerate(cells) if sum(cell) < degree]
    children = {}
    for k in interior:
        children[k] = tuple(sorted(cells.index(tuple(a + (i == j) for i, a in enumerate(cells[k])))
                                   for j in range(dimension)))

    classes = {}
    boundary = {}
    count = 0
    for size in range(tokens+1):
        for display in combinations_with_replacement(range(len(cells)), size):
            key = tuple(sum(values[k][i] for k in display) for i in range(len(points)))
            classes.setdefault(key, []).append(display)
            piles = [0]*len(cells)
            for k in display:
                piles[k] += 1
            # Lexicographic order visits every cell before all its forward children.
            for k in interior:
                carry, piles[k] = divmod(piles[k], base)
                for child in children[k]:
                    piles[child] += carry
            assert boundary.setdefault(key, piles) == piles
            count += 1

    for k in interior:
        for n in range(1, base+1):
            key = tuple(n*v for v in values[k])
            expected = {(k,)*n}
            if n == base:
                expected.add(children[k])
            assert set(classes[key]) == expected
    print(f"b={base}, d={dimension}, degree <= {degree}, tokens <= {tokens}: "
          f"{count:,} displays, {len(classes):,} classes; first splits and finite joins agree.")


if __name__ == "__main__":
    check(2, 2, 3, 4)
    check(2, 3, 3, 4)
    check(3, 2, 3, 4)
    check(3, 3, 2, 4)
    check(10, 2, 2, 10)
