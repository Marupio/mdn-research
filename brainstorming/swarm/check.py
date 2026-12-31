"""Verify the scouts' main predictions. Optionally pass the binary circle C++ probe."""

from collections import Counter
from math import comb
import subprocess
import sys

from ring import ONE, X, add, multiply, sweep


def native_square(probe, grid):
    """Use the repository's native squared-radius probe with second coordinate zero."""
    cells = [f"{x} {y}" for x, y in grid]
    data = "\n".join([str(len(cells)), *cells, "0", ""])
    result = subprocess.run([probe], input=data, text=True, capture_output=True, check=True)
    digits = {}
    for row in result.stdout.splitlines():
        x, y, c = map(int, row.split())
        digits[x, y] = c
    return digits


def complete(raw, depth):
    """Require empty outgoing boundary and verify the finite count."""
    grid, tail = sweep(raw, 2, 2, depth)
    assert not tail and len(grid) == sum(raw.values())
    return grid


def powers():
    """Inspect both first and last layers, explicitly testing the proposed cutoff."""
    for k in range(1, 11):
        raw = {(0, 0): 2**k}
        grid = complete(raw, 256)
        layers = Counter(map(sum, grid))
        first, last = min(layers), max(layers)
        assert first == k
        assert {x for x, y in grid if x+y == k} == {i for i in range(k+1) if comb(k, i) % 2}
        if k in (2, 4, 8):
            visible, boundary = sweep(raw, 2, 2, k+1)
            assert len(visible) == 2 and sum(boundary.values()) == 2**k-2
        if k <= 3:
            assert last == 2*k-1
        if k == 4:
            visible, boundary = sweep(raw, 2, 2, 8)
            assert len(visible) == 12 and boundary == {(3, 5): 1, (4, 4): 2, (5, 3): 1}
            assert layers == {4: 2, 5: 2, 6: 4, 7: 4, 8: 2, 9: 2}
        print("origin", 2**k, "first", first, "last", last)
    for n in range(1, 129):
        for depth in range(1, 9):
            digits, _ = sweep({(0, 0): n}, 2, 2, depth)
            assert min(map(sum, digits), default=depth) == min(depth, (n & -n).bit_length()-1)


def line(probe):
    """Test expansion of a line seed, checking early digits without sweeping huge tails."""
    for n in range(2, 11):
        raw = {(i, 0): comb(n, i) for i in range(n+1)}
        grid = complete(raw, 256)
        assert len(grid) == 2**n and max(map(sum, grid)) > n
        moment = sum((2*(i-j)-n)**2 - 4*(i+j) for i, j in grid)
        assert moment == -n * 2**n
        assert sum(1 << i for i, j in grid if j == 0) == 3**n
        print("line power", n, "last", max(map(sum, grid)))
    for k in range(1, 13):
        grid = add(ONE, X)
        for _ in range(k):
            grid, _ = sweep(multiply(grid, grid), 2, 2, k+2)
        expected = {(i+1, k-i): 1 for i in range(k) if comb(k-1, i) % 2}
        assert grid == add(ONE, expected)
    if probe:
        for seed in (add(ONE, X), add(X, {(0, 1): 1})):
            grid = seed
            for _ in range(3):
                actual = native_square(probe, grid)
                grid = complete(multiply(grid, grid), 256)
                assert actual == grid
        print("Six complete native squares matched")


if __name__ == "__main__":
    powers()
    line(sys.argv[1] if len(sys.argv) > 1 else None)
