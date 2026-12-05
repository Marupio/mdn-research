"""Exact checks of the symmetric decomposition and the split-of-ten factorisations."""

import random
import unittest

from structure import (add, canonical, checkerboard_total, decompose, digit_total, is_symmetric_number, multiply, norm, rebuild,
                       same_number, shifted_axis_cell, single_cell, transpose)


def random_grid(generator, low, high):
    grid = {}
    for _ in range(7):
        value = generator.randrange(-9, 10)
        if value:
            grid[(generator.randrange(low, high), generator.randrange(low, high))] = value
    return grid


class Decomposition(unittest.TestCase):
    def test_every_grid_is_symmetric_plus_symmetric_times_x(self):
        generator = random.Random(2026)
        for _ in range(300):
            grid = random_grid(generator, -4, 5)
            symmetric, slanted = decompose(grid)
            self.assertTrue(same_number(grid, rebuild(symmetric, slanted)))

    def test_decomposition_ignores_the_choice_of_display(self):
        generator = random.Random(7)
        for _ in range(100):
            grid = random_grid(generator, -3, 4)
            x, y, amount = generator.randrange(-3, 4), generator.randrange(-3, 4), generator.randrange(-5, 6)
            carried = add(grid, {(x, y): -10 * amount, (x + 1, y): amount, (x, y + 1): amount})
            self.assertEqual(decompose(grid), decompose(carried))

    def test_integers_and_diagonal_cells_are_symmetric(self):
        self.assertEqual(decompose(single_cell(0, 0, 1234)), ({0: 1234}, {}))
        self.assertEqual(decompose(single_cell(3, 3, 2)), ({3: 2}, {}))
        self.assertFalse(is_symmetric_number(single_cell(1, 0)))

    def test_transpose_is_conjugation(self):
        generator = random.Random(11)
        for _ in range(100):
            grid = random_grid(generator, 0, 4)
            self.assertTrue(is_symmetric_number(norm(grid)))
            self.assertTrue(is_symmetric_number(add(grid, transpose(grid))))


class SplitsOfTen(unittest.TestCase):
    def test_each_split_factors_a_symmetric_number(self):
        for a in range(-5, 16):
            product = multiply(shifted_axis_cell("X", a), shifted_axis_cell("Y", a))
            expected = add(single_cell(1, 1), single_cell(0, 0, -a * (10 - a)))
            self.assertTrue(same_number(product, expected))

    def test_half_difference_squares_to_a_symmetric_number(self):
        half = shifted_axis_cell("X", 5)
        difference = add(single_cell(1, 0), single_cell(0, 1, -1))
        self.assertTrue(same_number(add(half, half), difference))
        self.assertTrue(same_number(multiply(half, half),
                                    add(single_cell(0, 0, 25), single_cell(1, 1, -1))))
        self.assertTrue(same_number(transpose(half), {p: -v for p, v in half.items()}))

    def test_antisymmetric_grids_are_multiples_of_the_half_difference(self):
        generator = random.Random(5)
        half = shifted_axis_cell("X", 5)
        for _ in range(100):
            grid = random_grid(generator, 0, 4)
            antisymmetric = add(grid, transpose(grid), -1)
            symmetric, slanted = decompose(antisymmetric)
            quotient = {(d, d): v for d, v in slanted.items()}
            self.assertEqual(symmetric, {d: -5 * v for d, v in slanted.items()})
            self.assertTrue(same_number(antisymmetric, multiply(quotient, half)))


class Checksums(unittest.TestCase):
    def test_carries_move_the_totals_by_eight_and_twelve(self):
        generator = random.Random(3)
        for _ in range(200):
            grid = random_grid(generator, -4, 5)
            display = canonical(grid)
            self.assertEqual((digit_total(display) - digit_total(grid)) % 8, 0)
            self.assertEqual((checkerboard_total(display) - checkerboard_total(grid)) % 12, 0)

    def test_integer_displays_carry_their_count_modulo_24(self):
        generator = random.Random(4)
        for _ in range(200):
            count = generator.randrange(1, 10 ** 12)
            display = canonical(single_cell(0, 0, count))
            self.assertEqual((digit_total(display) - count) % 8, 0)
            self.assertEqual((checkerboard_total(display) - count) % 12, 0)

    def test_squares_of_primes_above_three(self):
        for prime in (5, 7, 11, 13, 101, 997, 7919):
            display = canonical(single_cell(0, 0, prime * prime))
            self.assertEqual(digit_total(display) % 8, 1)
            self.assertEqual(checkerboard_total(display) % 12, 1)


if __name__ == "__main__":
    unittest.main()
