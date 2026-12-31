"""Decode decimal cross products from their complete finite displays.

Run python3 -B edges.py [path-to-the-existing-decimal-probe].
All inputs are nonempty fractional digit strings with trailing zeros removed.
"""
from collections import Counter, defaultdict
from itertools import product
import json
from math import comb, gcd
from pathlib import Path
from random import Random
from subprocess import check_output
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "research/phase_products"))
from canonical import normalize, verify_certificate


def cascade(word, terms, transpose=False):
    """Return the uncarried directional grid for 0.word."""
    assert word.isdigit() and word[-1] != "0" and terms >= 1
    out = {}
    for k, digit in enumerate(map(int, word), start=1):
        if digit:
            for j in range(terms):
                xy = (j, -k-j) if transpose else (-k-j, j)
                out[xy] = digit * (-1)**j * comb(k+j-1, j)
    return out


def multiply(left, right):
    """Convolve in the original two positional directions."""
    product_grid = defaultdict(int)
    for (x, y), a in left.items():
        for (u, v), b in right.items():
            product_grid[x+u, y+v] += a*b
    return dict(product_grid)


def canonical(raw):
    """Return the unique signed decimal sweep after checking the recorded carries."""
    swept = normalize(raw)
    assert verify_certificate(raw, swept)
    return swept.grid


def read_edges(grid, n, m):
    """Find lengths and two integer multiples from the two outside lines."""
    x0 = min(x for x, y in grid)
    y0 = min(y for x, y in grid)
    left_len, right_len = 1-n-x0, 1-m-y0
    assert min(left_len, right_len) >= 1
    left = sum(d * 10**(y-y0) for (x, y), d in grid.items() if x == x0)
    bottom = sum(d * 10**(x-x0) for (x, y), d in grid.items() if y == y0)
    scale = 10**(n+m-2)
    u, ur = divmod(left, (-1)**(n-1)*scale*comb(-x0-1, n-1))
    v, vr = divmod(bottom, (-1)**(m-1)*scale*comb(-y0-1, m-1))
    assert ur == vr == 0 and u > 0 and v > 0
    return left_len, right_len, u, v


def candidates(length_a, length_b, u, v):
    """List pairs compatible with the edges. Keep leading zeros."""
    for a in range(1, 10):
        b_word, remainder = divmod(u, a)
        b = b_word % 10
        if remainder or not b or b_word >= 10**length_b:
            continue
        a_word, remainder = divmod(v, b)
        if remainder or a_word % 10 != a or a_word >= 10**length_a:
            continue
        yield str(a_word).zfill(length_a), str(b_word).zfill(length_b)


def decode(grid, n, m):
    """Return the edges, the short list and every exact finite preimage."""
    target = canonical(grid)
    edges = read_edges(target, n, m)
    pairs = list(candidates(*edges))
    verified = []
    for x, y in pairs:
        trial = multiply(cascade(x, n), cascade(y, m, True))
        if canonical(trial) == target:
            verified.append((x, y))
    return edges, pairs, verified


def q_word(word, n):
    """Integer polynomial in q for 10^len(word) times the X word, low first."""
    # Endpoint form from BOUNDARY_PROOFS.md, using the original decimal tails.
    coeff = [int(word)] + [0]*(len(word)+n-1)
    for j in range(len(word)):
        weight = int(word[j:])*comb(n+j-1, j)
        for i in range(j+1):
            coeff[n+i] -= weight*(-1)**i*comb(j, i)
    return coeff


def q_product(a, b, n, m):
    """Cleared Laurent product. Its first position has degree 1-m-len(b)."""
    p, q = q_word(a, n), q_word(b, m)[::-1]
    out = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return tuple(out)


def primitive_pair(a, b):
    """Name one class modulo reciprocal scaling of the digit vectors."""
    d = gcd(*map(int, a))
    return tuple(int(x)//d for x in a), tuple(int(x)*d for x in b)


def two_places():
    """Enumerate all 90 x 90 pairs independently via the endpoint identity."""
    words = [f"{i:02}" for i in range(1, 100) if i%10]
    edges = Counter()
    for a, b in product(words, repeat=2):
        edges[int(a[-1])*int(b), int(b[-1])*int(a)] += 1
    print("Edges, multiplicity -> number of readings", dict(sorted(Counter(edges.values()).items())))
    assert max(edges.values()) == 5 and sum(edges.values()) == 8100
    for n, m in [(1, 1), (2, 2), (3, 1), (5, 7)]:
        classes = {}
        counts = Counter()
        for a, b in product(words, repeat=2):
            key = q_product(a, b, n, m)
            counts[key] += 1
            name = primitive_pair(a, b)
            assert classes.setdefault(key, name) == name
        assert max(counts.values()) == 4
        print((n, m), "product multiplicity -> number of products",
              dict(sorted(Counter(counts.values()).items())))


def test_grids():
    """Exercise unequal depths, leading zeros, large exact coefficients and re-carrying."""
    rng = Random(16122026)
    for i in range(72):
        a, b = [str(rng.randrange(10**rng.randrange(1, 10))) +
                str(rng.randrange(1, 10)) for _ in range(2)]
        n, m = rng.randrange(1, 11), rng.randrange(1, 9)
        raw = multiply(cascade(a, n), cascade(b, m, True))
        # Introduce a zero by an inverse carry far outside the original rectangle.
        raw[-31, -30] = 10
        raw[-30, -30] = raw[-31, -29] = -1
        e, _, hits = decode(raw, n, m)
        assert e == (len(a), len(b), int(a[-1])*int(b), int(b[-1])*int(a))
        assert (a, b) in hits and len(hits) <= 4
        assert all(q_product(x, y, n, m) == q_product(a, b, n, m) for x, y in hits)
    print("72 separately re-carried integer products, including unequal term counts")
    for a, b, c, d in product(range(1, 10), repeat=4):
        diff = a*b-c*d
        if all(v*diff % 100 == 0 for v in (a, b, c, d)):
            assert diff == 0
    print("All 6,561 last-digit quadruples satisfy the mod-100 implication")


def native(executable):
    """Use actual C++ text inputs, unlimited precision and the positive sign policy."""
    examples = [("37", "24", 2), ("74", "42", 2), ("03", "08", 2),
                ("12", "12", 2), ("314", "159", 3), ("001", "0709", 1),
                ("123", "4567", 4), ("909", "105", 7), ("1", "1", 21)]
    for a, b, n in examples:
        result = json.loads(check_output(
            [str(executable), "10", str(n-1), "2", "X", "0."+a, "multiply", "Y", "0."+b],
            text=True, timeout=8))
        grid = {(x, y): d for x, y, d in result["result"] if d}
        e, pairs, hits = decode(grid, n, n)
        assert e == read_edges(grid, n, n)
        assert (a, b) in hits
        for key, word in (("left", a), ("right", b)):
            source = {(x, y): d for x, y, d in result[key] if d}
            assert canonical(source) == canonical(cascade(word, n, key == "right"))
        print("native", a, b, "terms", n, "edges", e, "pairs", pairs, "exact", hits)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        native(Path(sys.argv[1]).resolve())
    test_grids()
    two_places()
