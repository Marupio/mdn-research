"""Exact checks of the fraction-display formula against the finite carry sweep."""

from math import gcd
import sys
import unittest

from fractals import (canonical, cascade_coefficient, decimal_digits, minimal_period,
                      predicted_digit, residual, residual_bounds, row_period_bound,
                      safe_cell, thirds_digit, x_fraction)

sys.setrecursionlimit(20000)
PLACES = 90
TERMS = 90


def carried(numerator, denominator, places=PLACES, terms=TERMS):
    return canonical(x_fraction(decimal_digits(numerator, denominator, places), terms))


class ThirdsClosedForm(unittest.TestCase):
    def test_every_safe_cell_matches(self):
        for numerator in (1, 2):
            grid = carried(numerator, 3)
            checked = 0
            for place in range(1, PLACES):
                for row in range(TERMS):
                    if safe_cell(place, row, PLACES, TERMS):
                        self.assertEqual(grid.get((-place - row, row), 0),
                                         thirds_digit(place, row, numerator))
                        checked += 1
            self.assertGreater(checked, 5000)

    def test_only_five_digit_values_occur(self):
        values = {thirds_digit(place, row) for place in range(1, 120) for row in range(120)}
        self.assertEqual(values, {-4, -3, 0, 3, 4})

    def test_closed_form_agrees_with_general_recursion(self):
        for numerator in (1, 2):
            for place in range(1, 60):
                for row in range(60):
                    self.assertEqual(thirds_digit(place, row, numerator),
                                     predicted_digit(numerator, 3, place, row))


class GeneralFractions(unittest.TestCase):
    def compare(self, numerator, denominator):
        grid = carried(numerator, denominator)
        for place in range(1, 36):
            for row in range(22):
                self.assertEqual(grid.get((-place - row, row), 0),
                                 predicted_digit(numerator, denominator, place, row),
                                 (numerator, denominator, place, row))

    def test_denominators_coprime_to_ten(self):
        for denominator in (7, 9, 11, 13, 21, 27, 37):
            for numerator in range(1, denominator):
                if gcd(numerator, denominator) == 1:
                    self.compare(numerator, denominator)

    def test_denominators_sharing_a_factor_with_ten(self):
        for numerator, denominator in ((1, 6), (1, 12), (7, 15), (1, 14), (3, 35)):
            self.compare(numerator, denominator)

    def test_residuals_stay_in_the_proved_interval(self):
        lower, upper = residual_bounds()
        for place in range(1, 40):
            for row in range(20):
                self.assertTrue(lower <= residual(3, 7, place, row) <= upper)

    def test_finite_cutoff_selects_the_all_fives_branch(self):
        self.assertEqual(predicted_digit(5, 9, 1, 0), 5)
        for numerator, denominator in ((1, 18), (7, 45)):
            self.compare(numerator, denominator)


class RowPeriods(unittest.TestCase):
    def test_measured_periods_equal_the_proved_bound(self):
        places = terms = 260
        for numerator, denominator, rows in ((1, 3, 14), (1, 7, 7), (2, 7, 7), (1, 11, 11), (1, 13, 13)):
            grid = carried(numerator, denominator, places, terms)
            for row in range(rows):
                measured = minimal_period([grid.get((x, row), 0) for x in range(-200, -row)])
                self.assertEqual(measured, row_period_bound(denominator, row))


class Bookkeeping(unittest.TestCase):
    def test_cascade_coefficients_split_like_pascal(self):
        for place in range(1, 20):
            for row in range(1, 20):
                self.assertEqual(cascade_coefficient(place, row),
                                 cascade_coefficient(place + 1, row)
                                 + cascade_coefficient(place + 1, row - 1))

    def test_x_axis_row_is_the_balanced_decimal(self):
        grid = carried(1, 7, 40, 5)
        self.assertEqual([grid.get((-place, 0), 0) for place in range(1, 13)],
                         [1, 4, 3, -1, -4, -3, 1, 4, 3, -1, -4, -3])


if __name__ == "__main__":
    unittest.main()
