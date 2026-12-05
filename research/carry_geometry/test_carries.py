"""Check the finite witnesses against an independent, one-firing-at-a-time model."""

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
from random import Random
import subprocess
import unittest

from carries import advance, capacity, frontiers


def individual_firings(grid, base, cutoff, rng):
    """Fire random legal sites below cutoff; preserve all cells at the boundary."""
    cells = Counter(grid)
    while True:
        legal = [point for point, amount in cells.items()
                 if amount >= base and sum(point) < cutoff]
        if not legal:
            return +cells
        point = rng.choice(legal)
        cells[point] -= base
        for axis in range(len(point)):
            child = point[:axis] + (point[axis] + 1,) + point[axis + 1:]
            cells[child] += 1


def shifted(front):
    """Translate the entire front by one unit in every direction."""
    return {tuple(x + 1 for x in site): amount for site, amount in front.items()}


class CarryTests(unittest.TestCase):
    def test_random_order_including_boundary(self):
        rng = Random(1311)
        for dim, base, seed, cutoff in ((3, 2, 12, 12), (4, 2, 8, 8), (5, 2, 4, 6),
                                        (3, 3, 49, 11), (2, 10, 125, 7)):
            for _ in range(4):
                grid = Counter({(0,) * dim: seed})
                for _ in range(7):
                    grid[tuple(rng.randrange(2) for _ in range(dim))] += rng.randrange(3)
                swept = Counter()
                front = {}
                for layer in range(cutoff):
                    front = Counter(front)
                    front.update({k: v for k, v in grid.items() if sum(k) == layer})
                    digits, front = advance(front, base)
                    swept.update(digits)
                swept.update(front)
                swept.update({k: v for k, v in grid.items() if sum(k) >= cutoff})
                self.assertEqual(individual_firings(grid, base, cutoff, rng), swept)

    def test_static_and_translated_binary_fronts(self):
        for dim, last_finite, wave_end, start, shift_start in (
                (3, 7, 11, 3, 3), (4, 3, 7, 2, 1)):
            for seed in range(last_finite + 1):
                self.assertFalse(list(frontiers(seed, 2, dim, 5))[-1])
            first = list(frontiers(last_finite + 1, 2, dim, shift_start + dim))
            self.assertTrue(first[shift_start])
            self.assertEqual(shifted(first[shift_start]), first[shift_start + dim])
            for seed in range(last_finite + 1, wave_end + 1):
                layers = list(frontiers(seed, 2, dim, start + dim))
                self.assertEqual(layers[start], first[start])
                self.assertEqual(shifted(layers[start]), layers[start + dim])

    def test_signed_certificate_for_one_repeating_block(self):
        # Verify 8 - 8XYZ - P = 0 by explicit signed carries with no lost frontier.
        grid = Counter({(0, 0, 0): 8, (1, 1, 1): -8})
        ones = []
        for layer, front in enumerate(frontiers(8, 2, 3, 5)):
            if layer >= 3:
                ones.extend(site for site, amount in front.items() if amount % 2)
        self.assertEqual(len(ones), 27)
        grid.subtract(ones)
        for layer in range(6):
            for site in [p for p in grid if sum(p) == layer]:
                shift, remainder = divmod(grid.pop(site), 2)
                self.assertEqual(remainder, 0)
                for i in range(3):
                    child = site[:i] + (site[i]+1,) + site[i+1:]
                    grid[child] += shift
        self.assertFalse(any(grid.values()))

    def test_escape_certificates(self):
        for dim, seed, layer, count, bound in ((3, 12, 11, 378, 324), (4, 8, 7, 400, 352)):
            frontier = list(frontiers(seed, 2, dim, layer))[-1]
            self.assertEqual(sum(frontier.values()), count)
            self.assertEqual(capacity(layer, 2, dim), bound)
            self.assertGreater(count, bound)
        frontier = list(frontiers(4, 2, 5, 5))[-1]
        self.assertEqual(frontier[(1,) * 5], 10)

    def test_capacity_tail_identity(self):
        from math import comb

        for dim in range(3, 12):
            for base in range(2, dim):
                self.assertEqual(capacity(0, base, dim),
                                 (base - 1) / (1 - Fraction(base, dim))**dim)
                for layer in range(9):
                    now = (base - 1) * comb(layer + dim - 1, dim - 1)
                    self.assertEqual(capacity(layer, base, dim),
                                     now + Fraction(base, dim) * capacity(layer + 1, base, dim))

    def test_critical_and_subcritical(self):
        for dim, base in ((1, 2), (2, 2), (3, 3), (4, 4), (3, 4), (2, 10)):
            for seed in range(66):
                self.assertFalse(list(frontiers(seed, base, dim, 45))[-1])

    def test_two_axis_backend(self):
        probe = Path(__file__).resolve().parents[2] / "build/fraxis/fraxis_probe"
        if not probe.exists():
            self.skipTest("build the repository's two-axis fraxis_probe to run this comparison")
        for base in (2, 3, 5, 10):
            for seed in (1, 7, 8, 12, 27, 125):
                args = [str(probe), str(base), "4", "-1", "2", "X", "double",
                        str(seed), "0", "0", "0"]
                result = subprocess.run(args, check=True, capture_output=True, text=True, timeout=10)
                backend = {(x, y): v for x, y, v in json.loads(result.stdout) if v}
                expected = {}
                for layer in frontiers(seed, base, 2, 80):
                    if not layer:
                        break
                    digits, _ = advance(layer, base)
                    expected.update(digits)
                else:
                    self.fail("cutoff reached without stabilization")
                self.assertEqual(backend, expected)


if __name__ == "__main__":
    unittest.main()
