"""Fire whole piles with exact integers, then compare with Pascal's triangle.

Run from the project root: python3 -B research/pascal_piles/check.py
Add --figure to redraw pile.png (needs matplotlib and numpy).
"""
import random
import sys
from collections import Counter
from math import comb
from pathlib import Path


def settle(chips, b, rows=None):
    """Return the settled counts, row by row, using only the firing rule."""
    arrivals, out = [chips], []
    while any(arrivals) and (rows is None or len(out) < rows):
        out.append([a % b for a in arrivals])
        fired = [0] + [a // b for a in arrivals] + [0]
        arrivals = [fired[i] + fired[i + 1] for i in range(len(fired) - 1)]
    return out


def predict(b, q, n):
    """Return the first n rows from binomial residues, without firing."""
    out, prev = [], None
    for i in range(n):
        row, digits = [], []
        for x in range(i + 1):
            if i:
                r = (prev[x] if x < i else 0) + (prev[x - 1] if x else 0)
            else:
                r = pow(b, n, q)
            rho = pow(b, n - 1 - i, q) * comb(i, x) % q
            while b * rho < r:
                rho += q
            row.append(rho)
            digits.append((b * rho - r) // q)
        out.append(digits)
        prev = row
    return out


def main():
    cases = 0
    for b in range(3, 14):
        for q in range(2, 30):
            for n in (1, 2, 5, 17, 30):
                seen = settle(b**n // q, b, n)
                seen += [[0] * (k + 1) for k in range(len(seen), n)]
                assert seen == predict(b, q, n), (b, q, n)
                cases += 1
    print("simulation equals prediction in", cases, "cases")
    for n in (27, 81, 243, 486):
        rows = settle(10**n // 3, 10)
        top = [c for r in rows[:n] for c in r]
        tail = [c for r in rows[n:] for c in r]
        print(f"{n} threes: eights {top.count(8)}/{len(top)}"
              f" = {top.count(8)/len(top):.3f},"
              f" below that {tail.count(8)/len(tail):.3f}")
    random.seed(1)
    rows = settle(random.randrange(10**242, 10**243), 10, 243)
    c = Counter(d for r in rows for d in r)
    t = sum(c.values())
    print("random 243-digit pile:", {d: round(c[d]/t, 3) for d in range(10)})


def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    random.seed(1)
    n = 243
    piles = ((10**n // 3, "243 threes"),
             (random.randrange(10**(n - 1), 10**n), "243 random digits"))
    fig, axes = plt.subplots(1, 2, figsize=(13, 6.8), layout="constrained")
    for ax, (m, name) in zip(axes, piles):
        rows = settle(m, 10)
        g = np.full((len(rows), 2 * len(rows)), np.nan)
        for i, r in enumerate(rows):
            for x, d in enumerate(r):
                j = len(rows) - i + 2 * x - 1
                g[i, j:j + 2] = d
        im = ax.imshow(g, cmap=plt.get_cmap("viridis", 10), vmin=-.5,
                       vmax=9.5, interpolation="nearest", aspect="auto")
        ax.axhline(n - .5, color="crimson", lw=1)
        ax.set_title("Pile size: " + name)
        ax.set_xticks([])
        ax.set_ylabel("row (number of steps from the start)")
    fig.colorbar(im, ax=axes, ticks=range(10), label="chips left in the cell")
    fig.savefig(Path(__file__).with_name("pile.png"), dpi=130)


if __name__ == "__main__":
    main()
    if "--figure" in sys.argv:
        figure()
