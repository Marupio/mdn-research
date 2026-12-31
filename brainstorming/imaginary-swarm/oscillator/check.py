"""Direct finite grid simulation. Run with Python 3 and assertions enabled."""
from collections import Counter
from itertools import product

ONE = {(0, 0): 1}
X = {(1, 0): 1}
Y = {(0, 1): 1}
STARTS = ((ONE, {}), ({}, ONE))


def sweep(raw, depth):
    """Keep layers below depth, discarding outward flux at that boundary."""
    counts = Counter(raw)
    result = {}
    for layer in range(depth):
        for j in range(layer + 1):
            k = layer - j
            carry, digit = divmod(counts[j, k], 2)
            if digit:
                result[j, k] = 1
            counts[j + 1, k] += carry
            counts[j, k + 1] += carry
    return result


def tick(pair, feedback, depth):
    left, right = pair
    raw = Counter()
    raw.subtract(left)
    for (j, k), a in feedback.items():
        for (p, q), b in right.items():
            raw[j + p, k + q] += a * b
    return right, sweep(raw, depth)


def run(pair, schedule, depth):
    for feedback in schedule:
        pair = tick(pair, feedback, depth)
    return pair


def minus(grid):
    return {cell: -digit for cell, digit in grid.items()}


def order(grid, depth):
    return min((j + k for j, k in grid), default=depth)


def grids(depth):
    cells = [(j, n - j) for n in range(depth) for j in range(n + 1)]
    for bits in product(range(2), repeat=len(cells)):
        yield {cell: 1 for cell, bit in zip(cells, bits) if bit}


def check():
    for depth in range(1, 11):
        pair = STARTS[0]
        for t in range(1, 2**depth + 1):
            pair = tick(pair, X, depth)
            if pair == STARTS[0]:
                break
        assert pair == STARTS[0] and t == 2**depth
    print("Fixed X, depths 1–10, first periods 2 through 1024")

    for depth in (1, 2, 3):
        values = list(grids(depth))
        schedules = product(values, repeat=4) if depth < 3 else (
            (a, b, minus(a), minus(b)) for a, b in product(values, repeat=2)
        )
        total = returns = 0
        for schedule in schedules:
            a, b, c, d = schedule
            predicted = (order(a, depth) + order(b, depth) >= depth
                         and sweep(minus(a), depth) == sweep(c, depth)
                         and sweep(minus(b), depth) == sweep(d, depth))
            actual = all(run(pair, schedule, depth) == pair for pair in STARTS)
            assert predicted == actual, (depth, schedule)
            total += 1
            returns += actual
        print(f"Depth {depth}, {returns} of {total} schedules return both basis pairs")
    assert run(STARTS[0], (X, Y, minus(X), minus(Y)), 3) == (
        {(0, 0): 1, (1, 1): 1}, {})
    assert run(STARTS[1], (X, {}, minus(X), {}), 2) == STARTS[1]
    assert run(STARTS[1], (X, {}), 2)[0] == X


if __name__ == "__main__":
    check()
