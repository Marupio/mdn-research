"""Finite checks for the inverse experiments, including failures of distinct claims."""
from itertools import product, combinations
from random import Random
import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "research/forward_completion"))
from windows import multiply as forward_product, sweep

from snapshot import (all_strips, contribution, recover, recover_repeated, response,
                      split, staircase)
from edges import cascade, multiply, q_product, decode, candidates


def histories(k, base=2):
    """Yield every legal triangular history of k layers."""
    for w in product(range(base), repeat=k*(k+1)//2):
        yield [list(w[t*(t+1)//2:(t+1)*(t+2)//2]) for t in range(k)]


def invertible(rows, prime):
    """Check rank by prime-field elimination, independent of the strip test."""
    basis = {}
    for original in rows:
        row = list(original)
        for i in range(len(row)):
            v = row[i] % prime
            if not v:
                continue
            if i not in basis:
                basis[i] = [x*pow(v, -1, prime) % prime for x in row]
                break
            row = [(x-v*y) % prime for x, y in zip(row, basis[i])]
    return len(basis) == len(rows[0])


def key(triangle):
    return tuple(v for row in triangle for v in row)


class WalkTests(unittest.TestCase):
    def test_product_edge_decoys(self):
        raw = multiply(cascade("37", 2), cascade("24", 2, True))
        e, pairs, hits = decode(raw, 2, 2)
        self.assertEqual(e, (2, 2, 168, 148))
        self.assertEqual(set(pairs), {("37", "24"), ("74", "42")})
        self.assertEqual(hits, [("37", "24")])
        self.assertNotEqual(q_product("37", "24", 2, 2), q_product("74", "42", 2, 2))
        raw = multiply(cascade("03", 2), cascade("08", 2, True))
        _, pairs, hits = decode(raw, 2, 2)
        self.assertEqual(len(pairs), 5)
        self.assertEqual(len(hits), 4)
        self.assertNotIn(("12", "12"), hits)

    def test_any_edge_multiplicity(self):
        # For each u mod 25200 the admissible last-digit pairs are fixed.
        # Intersect with transposed possibilities from v. Length checks can only remove pairs.
        classes = set()
        for u in range(25200):
            classes.add(frozenset((a, u//a%10) for a in range(1, 10)
                                  if u%a == 0 and u//a%10))
        rev = [frozenset((b, a) for a, b in c) for c in classes]
        self.assertEqual(len(classes), 175)
        large = {x & y for x in classes for y in rev if len(x & y) > 4}
        self.assertEqual(large, {frozenset([(3, 8), (4, 6), (6, 4), (8, 3), (2, 2)])})
        maximum = 5
        self.assertEqual(len(list(candidates(2, 2, 24, 24))), maximum)

    def test_staircase_and_counterexamples(self):
        for N, expected in [(8, [1024]*5), (9, [1024, 128, 256, 256, 512, 128])]:
            rows = [split(h, N) for h in histories(4)]
            for s, total in enumerate(expected):
                self.assertEqual(len({key(staircase(row, 4, s)) for row in rows}), total)
                self.assertEqual(len({tuple(row[s:s+4]) for row in rows}), 1024)
                if N == 8:
                    bad = {tuple(v % (2 << i) for i, v in enumerate(row[s:s+4])) for row in rows}
                    self.assertEqual(len(bad), 64)
            # These samples include arbitrary gaps. No modular reduction here.
            for positions in combinations(range(N), 4):
                self.assertEqual(len({tuple(r[i] for i in positions) for r in rows}), 1024)

    def test_exact_direct_decoder(self):
        rng = Random(712)
        for base, N, k, starts in [(2, 16, 6, range(11)), (3, 9, 4, range(6)),
                                  (10, 4, 3, range(2)), (10, 11, 5, [0])]:
            for s in starts:
                w = [[rng.randrange(base) for _ in range(t+1)] for t in range(k)]
                row = split(w, N, base)
                self.assertEqual([contribution(w, N, i, base) for i in range(N)], row)
                self.assertEqual(recover(staircase(row, k, s, base), N, s, base), w)

    def test_all_strip_rule(self):
        for N in range(1, 25):
            for k in range(1, N+1):
                matrix = [response(N, k-1, i) for i in range(N)]
                for p in (2, 3, 5, 7):
                    self.assertEqual(all_strips(N, k, p),
                                     all(invertible(matrix[s:s+k], p) for s in range(N-k+1)),
                                     (N, k, p))

    def test_correction(self):
        w = [[1], [0, 1], [1, 1, 0], [0, 1, 0, 1]]
        data = [v % 16 for v in split(w, 16)]
        for i in range(16):
            for mask in range(1, 16):
                received = data.copy()
                received[i] ^= mask
                received[(i+4)%16] = None
                self.assertEqual(w, recover_repeated(received, 4))
        for keep in product(range(4), repeat=4):
            received = [v if i//4 == keep[i%4] else None for i, v in enumerate(data)]
            self.assertEqual(w, recover_repeated(received, 4))
        blank = [0]*16
        alt = [v % 16 for v in split([[0], [0, 0], [0]*3, [1, 0, 0, 0]], 16)]
        self.assertEqual([i for i in range(16) if alt[i]], [0, 4, 8, 12])
        blank[0] = blank[4] = 8
        with self.assertRaises(ValueError):
            recover_repeated(blank, 4)

    def test_distance_and_no_deadline(self):
        # Nonzero last-row differences enumerate all candidate patterns for minimum distance.
        for N in (2, 4, 8, 16):
            for k in range(1, min(N, 10)+1):
                rows = [[0]*(t+1) for t in range(k-1)]
                weights = []
                for last in product(range(2), repeat=k):
                    if any(last):
                        field = split(rows+[list(last)], N)
                        weights.append(sum(v % 2**k != 0 for v in field))
                self.assertEqual(min(weights), N//(1 << (k.bit_length()-1)))
        delayed = {tuple((x >> 1) % 4 for x in split(h, 8)[2:5]) for h in histories(3)}
        self.assertEqual(len(delayed), 64)

    def test_forward_ring(self):
        rng = Random(1632)
        for b, k, N in [(2, 4, 8), (2, 5, 8), (3, 3, 9), (10, 3, 5)]:
            for _ in range(5):
                p, q = [[[rng.randrange(b) for _ in range(t+1)] for t in range(k)]
                        for field in range(2)]
                grids = [{(i, t-i): v for t, row in enumerate(w) for i, v in enumerate(row)}
                         for w in (p, q)]
                raw = forward_product(*grids)
                expected, overflow = sweep(raw, b, 2, k)
                self.assertTrue(all(x+y >= k for x, y in overflow))
                x, y = split(p, N, b), split(q, N, b)
                z = [0]*(2*N)
                for i, u in enumerate(x):
                    for j, v in enumerate(y):
                        z[i+j] += u*v
                        z[i+j+1] += u*v
                digits = recover(staircase(z, k, 0, b), 2*N, 0, b)
                answer = {(i, t-i): v for t, row in enumerate(digits)
                          for i, v in enumerate(row) if v}
                self.assertEqual(expected, answer)
                self.assertEqual([v % b**k for v in split(digits, 2*N, b)],
                                 [v % b**k for v in z])

    def test_snapshot_product_and_carry(self):
        # Compare forward grid convolution with the convolution of two snapshots.
        a = [[1], [3, 2], [4, 0, 5]]
        b = [[2], [1, 7]]
        for base in [2, 10]:
            x, y = split(a, 6, base), split(b, 4, base)
            product = [[0]*(i+1) for i in range(4)]
            for t, r in enumerate(a):
                for u, s in enumerate(b):
                    for j, v in enumerate(r):
                        for l, w in enumerate(s):
                            product[t+u][j+l] += v*w
            z = [0]*9
            for i, v in enumerate(x):
                for j, w in enumerate(y):
                    z[i+j] += v*w
            self.assertEqual(split(product, 9, base), z)
            self.assertEqual(split([[base]], 9, base), split([[0], [1, 1]], 9, base))
            self.assertEqual(split([[base]], 9, base), split([[-base], [2, 2]], 9, base))


if __name__ == "__main__":
    unittest.main(verbosity=2)
