"""Exact finite checks for the support and density arguments in SUPPORT.md."""

from math import comb
from random import Random
import unittest

from fractals import canonical, cascade_coefficient, decimal_digits, predicted_digit, x_fraction


class DisplaySupport(unittest.TestCase):
    def test_both_directions_of_the_local_comparison(self):
        for a, q in ((1, 3), (3, 7), (1, 9), (5, 9), (2, 21), (1, 49), (8, 121)):
            length = 1
            while 5 * q >= 8 * 5**length:
                length += 1
            grid = canonical(x_fraction(decimal_digits(a, q, 110), 20))
            for s in range(36):
                for i in range(20):
                    digit = grid.get((-s - 1 - i, i), 0)
                    self.assertEqual(digit, predicted_digit(a, q, s + 1, i))
                    c = cascade_coefficient(s + 1, i)
                    if digit:
                        sources = [(s, i), (s + 1, i)]
                        if i:
                            sources.append((s + 1, i - 1))
                        self.assertTrue(any(comb(u + v, v) % q for u, v in sources))
                    if c % q:
                        # At offset j the row has fallen by some t in 0..j.
                        self.assertTrue(any((-s - 1 - j - (i - t), i - t) in grid
                                            for j in range(length)
                                            for t in range(min(j, i) + 1)))

    def test_cellwise_equality_can_fail_both_ways(self):
        # Both examples belong to the same fraction, 1/9.
        for s, i, residue, digit in ((2, 12, 1, 0), (8, 4, 0, -1)):
            self.assertEqual(cascade_coefficient(s + 1, i) % 9, residue)
            self.assertEqual(predicted_digit(1, 9, s + 1, i), digit)

    def test_kummer_square_counts(self):
        # A maximum of one outgoing carry gives an exact two-term correction.
        for p, max_k in ((3, 4), (7, 2)):
            a = p * (p + 1) // 2
            b = p * (p - 1) // 2
            for k in range(1, max_k + 1):
                side = p**k
                coefficients = [comb(s + i, i) for i in range(side) for s in range(side)]
                self.assertEqual(sum(c % p != 0 for c in coefficients), a**k)
                one_carry = b * a**(k - 1)
                if k >= 2:
                    one_carry += (k - 1) * b**2 * a**(k - 2)
                self.assertEqual(sum(c % (p*p) != 0 for c in coefficients),
                                 a**k + one_carry)

    def test_zero_digits_obey_the_share_bound_in_a_finite_grid(self):
        rng = Random(763)
        digits = [rng.randrange(10) for _ in range(64)]
        grid = canonical(x_fraction(digits, 30))
        tail = int("".join(map(str, digits)))
        scale = 10**len(digits)
        zeros = 0
        for s in range(len(digits)):
            for i in range(30):
                if (-s - 1 - i, i) not in grid:
                    zeros += 1
                    residue = (-cascade_coefficient(s + 1, i) * tail) % scale
                    self.assertTrue(10 * residue <= scale or 8 * residue >= 7 * scale)
            scale //= 10
            tail %= scale
        self.assertGreater(zeros, 0)


if __name__ == "__main__":
    unittest.main()
