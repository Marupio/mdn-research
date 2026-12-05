import itertools
import random
import unittest

from sympy import cancel, symbols

from recover import recover


class RecoveryTests(unittest.TestCase):
    def test_long_steps_miss_part_of_the_grid(self):
        with self.assertRaises(ValueError):
            recover({(0, 0): 10, (2, 0): -1, (0, 2): -1})

    def test_scrambled_presentations(self):
        rng = random.Random(4322)
        for dimension in range(2, 8):
            for base in (2, 6, 10, 31):
                for _ in range(20):
                    basis = [[int(i == j) for j in range(dimension)] for i in range(dimension)]
                    for _ in range(9):
                        i, j = rng.sample(range(dimension), 2)
                        basis[i] = [x - y for x, y in zip(basis[i], basis[j])]
                    signs = [rng.choice((-1, 1)) for _ in basis]
                    translation = [rng.randrange(-8, 9) for _ in basis]
                    sign = rng.choice((-1, 1))
                    relation = {tuple(translation): sign * base}
                    expected = sorted(zip(signs, map(tuple, basis)))
                    for direction, row in zip(signs, basis):
                        term = tuple(x + y for x, y in zip(row, translation))
                        relation[term] = -sign * direction
                    self.assertEqual(recover(relation), (base, expected))

    def test_bounded_binary_frames_without_reading_generator(self):
        # Eliminate Y by the carry, clear denominators and compare polynomial coefficients.
        # Every exponent in each proposed 2-axis frame lies between -1 and 1.
        from sympy import Poly
        x = symbols('x')
        for base in (2, 3, 10):
            y = base - x
            candidates = []
            for i, j in itertools.product(range(-1, 2), repeat=2):
                for sign in (-1, 1):
                    value = Poly(sign * x**(1+i) * y**(1+j), x)
                    candidates.append((i, j, sign, value))
            found = []
            for a, c in itertools.combinations(candidates, 2):
                if abs(a[0]*c[1] - a[1]*c[0]) != 1:
                    continue
                if a[3] + c[3] == Poly(base*x*y, x):
                    found.append({a[:3], c[:3]})
            self.assertEqual(found, [{(1, 0, 1), (0, 1, 1)}])

    def test_new_involution_after_inverting_the_base(self):
        for d in (2, 3, 5):
            b = 10
            axes = list(symbols(f'x:{d-1}'))
            axes.append(b - sum(axes))
            changed = [b*b/axes[0], *[-b*t/axes[0] for t in axes[1:]]]
            self.assertEqual(cancel(sum(changed) - b), 0)
            twice = [b*b/changed[0], *[-b*t/changed[0] for t in changed[1:]]]
            self.assertTrue(all(cancel(v-w) == 0 for v, w in zip(axes, twice)))
