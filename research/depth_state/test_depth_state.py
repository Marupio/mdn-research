"""Exact checks for the depth-state study of mixed products."""

import unittest

from depth_state import (cells_identifying_phase, digit_distribution, far_end_identity_holds,
                         is_uniform, own_diagonal_residues, phase_windows, revealed_window)


class FarEnd(unittest.TestCase):
    def test_y_tenth_is_the_x_tenth_slid_to_its_far_end(self):
        for terms in range(1, 60):
            self.assertTrue(far_end_identity_holds(terms))


class FuzzyProduct(unittest.TestCase):
    def setUp(self):
        self.windows = phase_windows(1, 1)

    def test_ten_phases(self):
        self.assertEqual(len(self.windows), 10)

    def test_every_own_diagonal_cell_shows_each_digit_once(self):
        for k in range(-4, 5):
            self.assertTrue(is_uniform(digit_distribution(self.windows, (k - 1, -k - 1))))
            self.assertTrue(is_uniform(own_diagonal_residues(1, 1, k)))

    def test_any_own_diagonal_cell_identifies_the_phase(self):
        for k in range(-4, 5):
            self.assertTrue(cells_identifying_phase(self.windows, [(k - 1, -k - 1)]))

    def test_cells_above_show_only_zero_or_minus_one(self):
        seen = set()
        for window in self.windows:
            seen.update(value for (x, y), value in window.items() if x + y > -2)
        self.assertEqual(seen, {-1})


class LongerProducts(unittest.TestCase):
    def test_centre_residues(self):
        expected = {
            (2, 1): {0: 20, 1: 20, 3: 10, 5: 20, 6: 20, 8: 10},
            (2, 2): {0: 50, 1: 100, 4: 100, 5: 50, 6: 100, 9: 100},
            (3, 1): {0: 450, 1: 50, 4: 150, 5: 150, 6: 150, 9: 50},
            (3, 2): {0: 4000, 1: 1000, 5: 4000, 6: 1000},
            (4, 1): {0: 4000, 1: 1000, 5: 4000, 6: 1000},
        }
        for (a, c), counts in expected.items():
            self.assertEqual(dict(own_diagonal_residues(a, c, 0)), counts)
            self.assertEqual(dict(own_diagonal_residues(c, a, 0)), counts)

    def test_one_cell_no_longer_identifies_the_phase(self):
        windows = phase_windows(2, 1)
        self.assertEqual(len(windows), 100)
        for k in range(-3, 4):
            self.assertFalse(cells_identifying_phase(windows, [(k - 2, -k - 1)]))


class NothingCanBeDiscarded(unittest.TestCase):
    def test_same_phase_difference_is_brought_to_the_centre(self):
        for terms, shift in ((8, 10), (21, 10), (8, 20), (15, 30)):
            self.assertEqual(revealed_window(terms, shift, terms),
                             {(0, 0): -1, (-shift, shift): 1})


if __name__ == "__main__":
    unittest.main()
