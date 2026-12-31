"""Test the binary pile floor(2^n/q) against Pascal's triangle modulo odd q.

Run from the project root: python3 -B research/pascal_piles/binary.py
Add --figure to redraw binary.png (needs matplotlib). Needs numpy.
"""
import random
import sys
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from check import settle


def entries(q, n):
    """Yield row index, chips left and entries, using parity alone."""
    r = np.array([pow(2, n, q)], dtype=np.int64)
    for i in range(n):
        left = r & 1
        rho = (r + q * left) >> 1
        yield i, left, rho
        r = np.zeros(i + 2, dtype=np.int64)
        r[:-1] += rho
        r[1:] += rho


def compare():
    """Compare with blind firing, Pascal residues and the row-sum law."""
    rows = 0
    for q in range(3, 40, 2):
        for n in (1, 2, 7, 30, 100):
            seen, total = settle(2**n // q, 2, n), 0
            seen += [[0] * (k + 1) for k in range(len(seen), n)]
            for i, left, rho in entries(q, n):
                assert seen[i] == left.tolist()
                assert all(int(rho[x]) % q == pow(2, n-1-i, q)*comb(i, x) % q
                           for x in range(i + 1))
                total += int(left.sum())
                assert 2 * int(rho.sum()) == pow(2, n, q) + q * total
                rows += 1
    print("firing, residues and row sums agree in", rows, "rows")


def rays(q, n):
    """Test the larger-parent rule where a cell and both parents vanish."""
    cells = gentle = broken = 0
    prev = None
    for i, _, rho in entries(q, n):
        if i > 1:
            a, b, c = prev[:-1], prev[1:], rho[1:-1]
            zero = (a % q == 0) & (b % q == 0) & (c % q == 0)
            a, b, c = a[zero] // q, b[zero] // q, c[zero] // q
            near = abs(a - b) <= 1
            cells += len(a)
            gentle += int(near.sum())
            broken += int((c != np.maximum(a, b))[near].sum())
        prev = rho
    print(f"q={q}: {cells} cells in empty regions, {gentle/cells:.4f} have"
          f" parents within one step, rule broken {broken} times")


def growth(q, sizes):
    total = largest = 0
    for i, left, rho in entries(q, max(sizes)):
        total += int(left.sum())
        largest = max(largest, int(rho.max()))
        if i + 1 in sizes:
            n = i + 1
            print(f"q={q} rows={n}: ones {2*total/(n*(n+1)):.4f},"
                  f" largest entry/q {largest/q:.1f}")


def spelling():
    """Check that the edge of a pile spells its size in the base."""
    random.seed(3)
    for b in (2, 3, 10):
        m = random.getrandbits(200)
        edge = [row[0] for row in settle(m, b, 200)]
        assert sum(d * b**i for i, d in enumerate(edge)) == m
    print("edge digits spell the pile in bases 2, 3 and 10")


def figure(n=729):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    random.seed(1)
    pascal, row = [], np.array([1])
    for _ in range(n):
        pascal.append(row != 0)
        row = (np.append(row, 0) + np.append(0, row)) % 3
    panels = (([left for _, left, _ in entries(3, n)],
               f"Chips left: pile of 2^{n}/3"),
              (pascal, "Pascal's triangle: not a multiple of 3"),
              (settle(random.getrandbits(n), 2, n), "Chips left: random pile"))
    fig, axes = plt.subplots(1, 3, figsize=(20, 7), layout="constrained")
    for ax, (rows, title) in zip(axes, panels):
        g = np.full((n, 2 * n), np.nan)
        for i, r in enumerate(rows):
            for x, d in enumerate(r):
                j = n - 1 - i + 2 * x
                g[i, j:j + 2] = d
        ax.imshow(g, cmap="gray_r", vmin=0, vmax=1, aspect="auto",
                  interpolation="nearest")
        ax.set_title(title)
        ax.set_xticks([])
        ax.set_ylabel("row")
    fig.savefig(Path(__file__).with_name("binary.png"), dpi=100)


if __name__ == "__main__":
    compare()
    spelling()
    for q in (3, 5, 7):
        rays(q, 2187)
    growth(3, [3**k for k in range(3, 10)])
    growth(5, [5**k for k in range(2, 7)])
    growth(7, [7**k for k in range(2, 6)])
    if "--figure" in sys.argv:
        figure()
