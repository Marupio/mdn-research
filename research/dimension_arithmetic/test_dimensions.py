"""Compare symbolic results with a separate calculation on integer cell maps."""

from collections import defaultdict
from itertools import product
from math import comb, prod
from random import Random
import unittest

import sympy as sp

from dimensions import carry_form, coarsest_axes, finite_on_axes, independent_lifts, split


def trim(grid):
    return {pos: value for pos, value in grid.items() if value}


def multiply(left, right):
    out = defaultdict(int)
    for first, a in left.items():
        for second, b in right.items():
            out[tuple(x + y for x, y in zip(first, second))] += a * b
    return trim(out)


def local_axis(dimensions, index):
    return tuple(int(i == index) for i in range(dimensions))


def same_grid(left, right, dimensions, base):
    """Repeated inverse carries clear the last coordinate, keeping every term."""
    pending = defaultdict(int, left)
    for pos, value in right.items():
        pending[pos] -= value
    height = max((pos[-1] for pos in pending), default=0)
    for level in range(height, 0, -1):
        layer = [(pos, value) for pos, value in pending.items() if pos[-1] == level]
        for pos, _ in layer:
            value = pending.pop(pos)
            lower = list(pos)
            lower[-1] -= 1
            pending[tuple(lower)] += base * value
            for axis in range(dimensions - 1):
                target = list(lower)
                target[axis] += 1
                pending[tuple(target)] -= value
    return not any(pending.values())


def partitions(items):
    if not items:
        yield ()
        return
    first, *tail = items
    for blocks in partitions(tail):
        yield ((first,),) + blocks
        for index, block in enumerate(blocks):
            yield blocks[:index] + ((first,) + block,) + blocks[index + 1:]


def collapse_and_expand(grid, blocks, dimensions):
    """Keep the pivot slice, then expand each pivot as its full group of shifts."""
    output = defaultdict(int)
    origin = (0,) * dimensions
    for pos, digit in grid.items():
        if any(pos[i] for block in blocks for i in block[1:]):
            continue
        term = {origin: digit}
        for block in blocks:
            shifts = {local_axis(dimensions, i): 1 for i in block}
            for _ in range(pos[block[0]]):
                term = multiply(term, shifts)
        for target, value in term.items():
            output[target] += value
    return trim(output)


def symbolic(grid, axes):
    return sum(digit * prod(axis**k for axis, k in zip(axes, pos)) for pos, digit in grid.items())


def random_grid(rng, dimensions):
    out = defaultdict(int)
    for _ in range(6):
        pos = [0] * dimensions
        for _ in range(rng.randrange(4)):
            pos[rng.randrange(dimensions)] += 1
        out[tuple(pos)] += rng.randrange(-3, 4)
    return trim(out)


class DimensionTests(unittest.TestCase):
    def test_all_partitions_against_integer_cell_reconstruction(self):
        rng = Random(48103)
        for d in (2, 3, 4, 5):
            axes = sp.symbols(f"x0:{d}")
            all_blocks = list(partitions(list(range(d))))
            for case in range(10):
                base = (2, 7, 10)[case % 3]
                sample = random_grid(rng, d)
                chosen = rng.choice(all_blocks)
                grid = defaultdict(int, collapse_and_expand(sample, chosen, d))
                anchor = rng.choice([tuple([0] * d), local_axis(d, 0)])
                grid[anchor] -= base
                for axis in range(d):
                    shifted = list(anchor)
                    shifted[axis] += 1
                    grid[tuple(shifted)] += 1
                minimum = [set(group) for group in coarsest_axes(symbolic(grid, axes), axes, base)]
                for partition in all_blocks:
                    predicted = all(any({axes[i] for i in block} <= m for m in minimum)
                                    for block in partition)
                    rebuilt = collapse_and_expand(grid, partition, d)
                    self.assertEqual(predicted, same_grid(grid, rebuilt, d, base), (case, partition))

    def test_independent_products_and_vanishing_exception(self):
        x, y, z = sp.symbols("x y z")
        cases = [((x,), 3), ((x, y), 1), ((x, y), x), ((x, y), x * y),
                 ((x, y, z), z**2), ((x, y, z), x**2 + y * z)]
        for (left_axes, f), (right_axes, g) in product(cases, repeat=2):
            axes, left, right = independent_lifts(f, left_axes, g, right_axes)
            expected = len(coarsest_axes(f, left_axes)) * len(coarsest_axes(g, right_axes))
            self.assertEqual(len(coarsest_axes(left * right, axes)), expected)
        axes, left, right = independent_lifts(0, (x, y), x, (x, y))
        self.assertEqual(len(coarsest_axes(left * right, axes)), 1)

    def test_registered_and_independent_binary_shifts(self):
        x, y = sp.symbols("x y")
        self.assertEqual(len(coarsest_axes(x * x, (x, y))), 2)
        axes, first, second = independent_lifts(x, (x, y), x, (x, y))
        p, q, r, s = axes
        self.assertEqual(coarsest_axes(first + second, axes), ((p,), (q, r), (s,)))
        self.assertEqual(len(coarsest_axes(first * second, axes)), 4)
        finer, pair, third = independent_lifts(first * second, axes, x, (x, y))
        self.assertEqual(len(coarsest_axes(pair * third, finer)), 8)

    def test_distributivity_requires_reusing_the_same_registration(self):
        x, y = sp.symbols("x y")
        axes, first, second = independent_lifts(x, (x, y), x, (x, y))
        self.assertNotEqual(carry_form(first - second, axes), 0)
        self.assertEqual(len(coarsest_axes(2 * x, (x, y))), 2)
        self.assertEqual(len(coarsest_axes(first + second, axes)), 3)
        self.assertEqual(carry_form(2 * first - (first + first), axes), 0)

    def test_permuting_and_pooling_are_different(self):
        x, y, z = sp.symbols("x y z")
        number = x * y
        self.assertEqual(number.xreplace({x: y, y: x}), number)
        self.assertEqual(len(coarsest_axes(number, (x, y, z))), 3)

    def test_carry_relations_are_preserved_in_staged_splits(self):
        x, y, a, b, c, u, v, w, z = sp.symbols("x y a b c u v w z")
        first = ((a, b), (c,))
        second = ((u, v), (w,), (z,))
        direct = ((u, v, w), (z,))
        for f in (x + y - 10, x**2 * y - 5, x**-1, x / y):
            staged = split(split(f, (x, y), first), (a, b, c), second)
            self.assertEqual(carry_form(staged - split(f, (x, y), direct), (u, v, w, z)), 0)

    def test_exact_domain_of_finite_refinement(self):
        x, y, a, b, c, d = sp.symbols("x y a b c d")
        for n in range(1, 5):
            for fine_axes, blocks in [((a, b, c), ((a, b), (c,))),
                                      ((a, b, c, d), ((a, b), (c, d)))]:
                for f, finite in [(x**-n, False), ((10 - y)**n / x**n, True),
                                  (y**-n, len(blocks[1]) == 1), (1 / (x * y), False)]:
                    self.assertEqual(finite_on_axes(split(f, (x, y), blocks), fine_axes), finite)
        self.assertTrue(finite_on_axes(sp.Rational(1, 125), (x,)))
        self.assertFalse(finite_on_axes(sp.Rational(1, 7), (x,)))
        self.assertFalse(finite_on_axes(sp.Rational(1, 2), (x, y)))

    def test_poles_force_singletons_in_a_finite_laurent_grid(self):
        x, y, z, w = sp.symbols("x y z w")
        axes = (x, y, z, w)
        for power in (1, 2, 3):
            self.assertEqual(coarsest_axes(1 / x**power, axes), ((x,), (y, z, w)))
            self.assertEqual(coarsest_axes((x + y)**2 / z**power, axes), ((x, y), (z,), (w,)))
            self.assertEqual(coarsest_axes((10 - y - z - w)**power / x**power, axes), (axes,))
        with self.assertRaises(ValueError):
            coarsest_axes(1 / (x + y), axes)

    def test_independent_poles_cannot_cancel_in_a_product(self):
        x, y = sp.symbols("x y")
        for f, g in [(1 / x, y), (1 / x, x), (1 / x, 1 / y), (x / y, y / x)]:
            axes, left, right = independent_lifts(f, (x, y), g, (x, y))
            self.assertFalse(finite_on_axes(left * right, axes))

    def test_boundary_of_split_backward_shift_by_raw_convolution(self):
        for depth in (1, 2, 3, 8):
            axis_sum = {(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): 1}
            truncated = {}
            for level in range(depth):
                for middle in range(level + 1):
                    truncated[(-1 - level, middle, level - middle)] = (-1)**level * comb(level, middle)
            expected = {(0, 0, 0): 1}
            for middle in range(depth + 1):
                expected[(-depth, middle, depth - middle)] = -(-1)**depth * comb(depth, middle)
            self.assertEqual(multiply(axis_sum, truncated), expected)


if __name__ == "__main__":
    unittest.main()
