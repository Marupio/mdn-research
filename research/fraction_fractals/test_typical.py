"""Exact finite checks for the uniform-digit argument in TYPICAL.md."""

from collections import Counter
from fractions import Fraction
import unittest

from fractals import canonical, x_fraction
from typical import (digit_counts, display, fraction_stream, frequency,
                     leading_digit_identity, places_needed, random_stream)

CONVENTIONS = ((10, -4), (10, -2), (10, -7), (7, -3), (5, -2))


def free_cells(height, depth):
    """Top column and lower diagonal of the trapezoid of offsets (place, row)."""
    return [(0, r) for r in range(height + 1)] + [(j, -j) for j in range(1, depth + 1)]


def ratio(cell, s, row, base):
    """n(s + j, row + r) / n(s, row) as an exact fraction."""
    j, r = cell
    return Fraction(frequency(s + j, row + r, base), frequency(s, row, base))


def rank(matrix):
    """Rank of a list of rows of Fractions by elimination."""
    rows = [list(row) for row in matrix]
    found = 0
    for column in range(len(rows[0])):
        pivot = next((k for k in range(found, len(rows)) if rows[k][column]), None)
        if pivot is None:
            continue
        rows[found], rows[pivot] = rows[pivot], rows[found]
        for k in range(found + 1, len(rows)):
            factor = rows[k][column] / rows[found][column]
            rows[k] = [a - factor * b for a, b in zip(rows[k], rows[found])]
        found += 1
    return found


class Sweep(unittest.TestCase):
    def test_column_sweep_equals_the_grid_model(self):
        for base, low in CONVENTIONS:
            for digits in (random_stream(5, 70, base), fraction_stream(3, 7, 70, base)):
                side = 18
                grid = display(digits, side, base, low)
                model = canonical(x_fraction(digits, side), base, low)
                for row in range(side):
                    for s in range(side):
                        self.assertEqual(grid[row][s], model.get((-s - 1 - row, row), 0),
                                         (base, low, s, row))


class LeadingDigitFormula(unittest.TestCase):
    def test_formula_and_residual_bounds_hold_at_every_cell(self):
        for base, low in CONVENTIONS:
            for seed in (1, 2):
                checked, mismatched, out_of_bounds = leading_digit_identity(
                    random_stream(seed, 60, base), 24, base, low)
                self.assertEqual(checked, 60 * 24)
                self.assertEqual(mismatched, 0)
                self.assertEqual(out_of_bounds, 0)

    def test_two_way_window_holds_at_most_two_of_the_candidates(self):
        for base in range(5, 13):
            for low in range(3 - base, -1):
                lower = Fraction(-low - 1, base - 2)
                upper = Fraction(-low, base - 2)
                self.assertTrue(0 < lower and upper < 1)
                for step in range(97 * base):
                    start = Fraction(step, 97 * base * base)
                    inside = sum(lower <= start + Fraction(k, base) <= upper
                                 for k in range(base))
                    self.assertLessEqual(inside, 2)


class FreeCoordinates(unittest.TestCase):
    def test_top_column_and_diagonal_rebuild_every_frequency(self):
        base, height, depth, s, row = 10, 3, 5, 6, 9
        known = {cell: frequency(s + cell[0], row + cell[1], base)
                 for cell in free_cells(height, depth)}
        for j in range(depth):
            for r in range(-j, height + 1):
                known[(j + 1, r)] = base * known[(j, r)] - known[(j + 1, r - 1)]
        self.assertEqual(len(known), sum(height + j + 1 for j in range(depth + 1)))
        for (j, r), value in known.items():
            self.assertEqual(value, frequency(s + j, row + r, base))

    def test_free_frequencies_are_linearly_independent(self):
        for height, depth in ((0, 1), (1, 2), (2, 3), (3, 4)):
            cells = free_cells(height, depth)
            points = [(2 + 3 * k, depth + 1 + k * k + 2 * k) for k in range(len(cells) + 2)]
            matrix = [[ratio(cell, s, row, 10) for cell in cells] for s, row in points]
            self.assertEqual(rank(matrix), len(cells))

    def test_no_combined_frequency_repeats_more_than_once_per_row_on_average(self):
        height, depth, side = 1, 2, 40
        cells = free_cells(height, depth)
        for weights in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
                        (1, -1, 0, 0), (2, 0, 1, -1), (3, 1, -2, 5), (-10, 0, 1, 0)):
            values = Counter()
            for row in range(depth, depth + side):
                for s in range(side):
                    values[sum(w * frequency(s + j, row + r, 10)
                               for w, (j, r) in zip(weights, cells))] += 1
            self.assertLessEqual(max(values.values()), side, weights)


class Statistics(unittest.TestCase):
    def test_typical_square_is_uniform_and_fraction_square_is_sparse(self):
        side = 150
        places = places_needed(side)
        grid = display(random_stream(1, places), side)
        counts = digit_counts(grid, side)
        self.assertEqual(set(counts), set(range(-4, 6)))
        for digit in range(-4, 6):
            self.assertLess(abs(counts[digit] / side ** 2 - 0.1), 0.01)
        sparse = digit_counts(display(fraction_stream(1, 7, places), side), side)
        self.assertLess(1 - sparse[0] / side ** 2, 0.4)

    def test_other_bases_fill_all_but_one_cell_in_base(self):
        side = 120
        for base, low in ((7, -3), (5, -2)):
            grid = display(random_stream(11, places_needed(side, base), base), side, base, low)
            counts = digit_counts(grid, side)
            self.assertLess(abs(counts[0] / side ** 2 - 1 / base), 0.01)


if __name__ == "__main__":
    unittest.main()
