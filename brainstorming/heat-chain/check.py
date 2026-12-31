"""Finite attacks on the equilibrium predictions. Optional native binary argument."""

from collections import Counter
from itertools import product
from subprocess import run
import sys

from chain import (EXAMPLES, X, Y, add, classify, delayed, generator, heights,
                   multiply, obstruction, polynomial, profile, sweep)
from local import feasible


def inverse_digits(depth):
    """Closed occupied-cell prediction for the example with the infinite solution."""
    ans = {}
    for j in range(depth):
        for i in range(depth-j):
            if ((j == 0 and (i == 0 or i % 2 == 1))
                    or (j == 1 and (i == 3 or (i >= 6 and i % 6 < 3)))
                    or (j >= 2 and i == 3)):
                ans[i, j] = 1
    return ans


def direct_check():
    """Solve the site equations independently for each word, gap and cutoff."""
    count = 0
    for length in range(1, 9):
        census = Counter()
        for signs in product("+-", repeat=length-1):
            word = "".join(signs)
            kind = classify(word, length)[0]
            census[kind] += 1
            for gap in sorted({1, 2, 4, 8, length}):
                kind = classify(word, gap)[0]
                failure, tails = obstruction(word, gap, 8)
                assert (failure is None) == (kind != "impossible"), (word, gap)
                for depth in range(1, 9):
                    assert feasible(word, gap, depth) == (
                        failure is None or depth <= failure+1), (word, gap, depth)
                    count += 1
                if kind != "impossible":
                    profile(word, gap, 8)
        print("links", length, "gap = length", dict(census))
        if length <= 7:
            assert not census["infinite"]
        else:
            assert census == {"infinite": 20, "finite": 32, "impossible": 76}
    print(count, "independent local feasibility comparisons")


def delayed_check():
    """Test both sides of the proposed deadline and all small signed readings."""
    comparisons = 0
    for r in range(3, 9):
        word = delayed(r)
        assert polynomial(generator(word)) == {0: 2**r, r-1: 2**(r-1)}
        for m in range(r, r+5):
            layer = r + (m-r+1)*(r-1)
            assert obstruction(word, 2**m, layer)[0] == layer-1
            if r <= 5:
                assert feasible(word, 2**m, layer)
                assert not feasible(word, 2**m, layer+1)
                comparisons += 2
            for a in range(-16, 17):
                path = heights(word)
                total = sum((2*a)**j * (2-2*a)**(r-j) for j in path)
                assert total % (2**(r+1)) == 2**r
        print("span", r, "links", len(word)+1, "first failing balance layers",
              [r+k*(r-1) for k in range(1, 6)])
    print(comparisons, "additional local checks bracketing the predicted failure")


def native(binary):
    """Check exact finite native arithmetic and every finite discrepancy outside."""
    count = 0
    for word, gap, depth in [(EXAMPLES[0], 8, 10), (EXAMPLES[2], 8, 16),
                             ("+", 2, 5), ("+-+-+", 2, 12)]:
        _, values, _ = profile(word, gap, depth)
        data = [word]
        for v in values:
            data.append(str(len(v))+" "+" ".join(f"{x} {y}" for x, y in v))
        result = run([binary], input="\n".join(data)+"\n", text=True,
                     check=True, capture_output=True, timeout=5)
        grids = []
        for line in result.stdout.splitlines():
            parts = list(map(int, line.split()))
            assert len(parts) % 3 == 0
            grids.append({(x, y): c for x, y, c in zip(*[iter(parts)]*3)})
        assert len(grids) == 3*len(word)
        for i, sign in enumerate(word, 1):
            a, b, c = grids[3*i-3:3*i]
            left, right = (X, Y) if sign == "+" else (Y, X)
            assert polynomial(a) == polynomial(add(values[i], values[i]))
            assert b == multiply(left, values[i-1])
            assert c == multiply(right, values[i+1])
            error = add(a, add(b, c), -1)
            digits, tail = sweep(error, 2, 2, depth)
            assert not digits and polynomial(error) == polynomial(tail)
            count += 1
    print(count, "native site checks including full residuals")


if __name__ == "__main__":
    assert [classify(w, 8)[0] for w in EXAMPLES] == ["finite", "impossible", "infinite"]
    for n in (4, 9, 18, 48):
        q, values, tails = profile(EXAMPLES[2], 8, n)
        assert q == inverse_digits(n)
        assert values[1] == multiply(inverse_digits(n-3), {(0, 3): 1})
    print("closed inverse and first site verified through layer 47")
    direct_check()
    delayed_check()
    if len(sys.argv) > 1:
        native(sys.argv[1])
