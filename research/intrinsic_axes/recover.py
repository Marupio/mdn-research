"""Read the radix and forward cells from a primitive carry relation in unknown unit coordinates."""

from sympy import Matrix


def recover(relation):
    """Return (base, signed axes) from a Laurent generator, up to a unit multiple.

    Keys are exponent tuples in a supplied basis of units modulo sign.
    The caller supplies a defining generator of an MDN presentation.
    """
    terms = {position: value for position, value in relation.items() if value}
    if not terms:
        raise ValueError("empty relation")
    dimension = len(next(iter(terms)))
    if dimension < 2 or len(terms) != dimension + 1:
        raise ValueError("expected one more term than directions")
    if any(len(position) != dimension for position in terms):
        raise ValueError("inconsistent exponent dimensions")
    heavy = [position for position, value in terms.items() if abs(value) >= 2]
    if len(heavy) != 1:
        raise ValueError("expected one distinguished carry term")
    origin = heavy[0]
    factor = 1 if terms[origin] > 0 else -1
    axes = []
    for position, value in terms.items():
        if position != origin:
            shift = tuple(x - y for x, y in zip(position, origin))
            axes.append((-factor * value, shift))
    if abs(Matrix([shift for _, shift in axes]).det()) != 1:
        raise ValueError("the proposed forward cells must form a lattice basis")
    return abs(terms[origin]), sorted(axes)


if __name__ == "__main__":
    # In anonymous reversible steps U,V,W the relation is
    # 10V - U - V²W + 1. Its distinguished term fixes the reference cell.
    print(recover({(0, 1, 0): 10, (1, 0, 0): -1, (0, 2, 1): -1, (0, 0, 0): 1}))
