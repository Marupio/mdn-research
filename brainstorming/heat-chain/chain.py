"""Exact balance on a binary forward line. Run from any directory with Python 3.10+."""

from collections import Counter
from itertools import accumulate
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "research"))
from forward_completion.windows import add, multiply, reciprocal, sweep

X, Y = {(1, 0): 1}, {(0, 1): 1}
EXAMPLES = ("++-+-++", "++-++-+", "+++-+-+")


def heights(word):
    """One layer index per link. '+' means X on the left, Y on the right."""
    if set(word) - set("+-"):
        raise ValueError("use + and - only")
    raw = list(accumulate((1 if c == "+" else -1 for c in word), initial=0))
    low = min(raw)
    return [v-low for v in raw]


def generator(word):
    """Uncarried grid whose multiples are exactly the compatible endpoint gaps."""
    path = heights(word)
    span = max(path)
    return dict(Counter((j, span-j) for j in path))


def order2(n):
    """Number of factors 2 in a nonzero signed integer."""
    if not n:
        raise ValueError("expected nonzero integer")
    return (n & -n).bit_length()-1


def polynomial(grid):
    """Eliminate Y via the carry identity, preserving exact signed coefficients."""
    result = Counter()
    for (x, y), value in grid.items():
        for j in range(y+1):
            result[x+j] += value * comb(y, j) * (-1)**j * 2**(y-j)
    return {i: c for i, c in result.items() if c}


def classify(word, gap):
    """Return status, first layer of D and the polynomial D/2^d when integral."""
    grid = generator(word)
    d = max(heights(word)) + min(map(order2, grid.values()))
    a = polynomial(grid)
    if not gap:
        return "finite", d, None
    if order2(gap) < d or min(map(order2, a.values())) < d:
        return "impossible", d, None
    unit = {(i, 0): c // 2**d for i, c in a.items()}
    assert unit[0, 0] % 2
    finite = len(a) == 1 and gap % a[0] == 0
    return "finite" if finite else "infinite", d, unit


def profile(word, gap, depth):
    """Return the zero-left site windows and full tails of all local residuals."""
    kind, d, unit = classify(word, gap)
    if kind == "impossible":
        raise ValueError("incompatible endpoints")
    q, inverse_tail = {}, {}
    if gap:
        inverse, inverse_tail = reciprocal(unit, 2, 2, depth)
        q = multiply(inverse, {(0, 0): gap // 2**d})
    path = heights(word)
    r = max(path)
    values, tails = [{}], []
    for j in path:
        total = add(values[-1], multiply(q, {(j, r-j): 1}))
        digits, tail = sweep(total, 2, 2, depth)
        values.append(digits)
        tails.append(tail)
    residuals = []
    for i, sign in enumerate(word, 1):
        left, right = (X, Y) if sign == "+" else (Y, X)
        sides = add(multiply(left, values[i-1]), multiply(right, values[i+1]))
        residuals.append(add(add(values[i], values[i]), sides, -1))
    residuals.append(add(values[-1], {(0, 0): gap}, -1))
    for error in residuals:
        visible, tail = sweep(error, 2, 2, depth)
        assert not visible and polynomial(tail) == polynomial(error)
        assert all(sum(p) >= depth for p in tail)
        tails.append(tail)
    return q, values, [inverse_tail, *tails]


def obstruction(word, gap, depth):
    """First layer where DQ cannot match gap below depth, or None. Retain tails."""
    grid = generator(word)
    digits, tail = sweep(grid, 2, 2, depth)
    tails = [tail]
    remainder = {(0, 0): gap}
    d = min(map(sum, digits), default=depth)
    leading = {x for x, y in digits if x+y == d}
    for layer in range(depth):
        visible, tail = sweep(remainder, 2, 2, layer+1)
        tails.append(tail)
        pending = {x for x, y in visible if x+y == layer}
        while pending:
            if layer < d:
                return layer, tails
            k = max(pending)-max(leading)
            if k < 0 or k > layer-d:
                return layer, tails
            pending.symmetric_difference_update(j+k for j in leading)
            remainder = add(remainder, multiply(grid, {(k, layer-d-k): 1}), -1)
    return None, tails


def delayed(r):
    """Build the Gray path and insert 2^(r−2) extra excursions at its top."""
    if r < 3:
        raise ValueError("need span at least three")
    path = [(i ^ (i >> 1)).bit_count() for i in range(1 << r)]
    top = path.index(r)
    path[top:top] = [r, r-1] * (1 << (r-2))
    return "".join("+" if b > a else "-" for a, b in zip(path, path[1:]))


if __name__ == "__main__":
    for switches in EXAMPLES:
        print(switches, heights(switches), polynomial(generator(switches)))
        print(classify(switches, 8))
        if obstruction(switches, 8, 8)[0] is None:
            q, values, tails = profile(switches, 8, 10)
            print("first interior grid", sorted(values[1]))
            print("nonempty tails", sum(map(bool, tails)))
