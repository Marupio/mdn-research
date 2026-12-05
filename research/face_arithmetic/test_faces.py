import itertools
import random
import unittest
from math import prod

from sympy import Poly, expand, symbols

from faces import glue_faces, hidden_part, on_face


class FaceTests(unittest.TestCase):
    def test_two_faces_must_agree_modulo_the_base(self):
        x, y = symbols('x y')
        for a, b in itertools.product(range(-11, 12, 3), repeat=2):
            if (a-b) % 10:
                with self.assertRaises(ValueError):
                    glue_faces([a, b], [x, y], 10)
            else:
                lift = glue_faces([a, b], [x, y], 10)
                self.assertEqual([on_face(lift, [x,y], i, 10) for i in (x,y)], [a,b])

    def test_reconstruction_under_varied_anchors_and_bases(self):
        rng = random.Random(982)
        for d, b in itertools.product((2, 3, 4), (2, 6, 10)):
            axes = list(symbols(f'x:{d}'))
            for _ in range(5):
                rng.shuffle(axes)
                grid = sum(rng.randrange(-5, 6)*prod(rng.choices(axes, k=rng.randrange(5)))
                           for _ in range(6))
                faces = [on_face(grid, axes, x, b) for x in axes]
                lift = glue_faces(faces, axes, b)
                inside = hidden_part(grid, lift, axes, b)
                residual = grid - lift - prod(axes)*inside
                self.assertEqual(expand(residual.subs(axes[0], b - sum(axes[1:]))), 0)

    def test_incompatible_three_faces(self):
        axes = list(symbols('x y z'))
        with self.assertRaises(ValueError):
            glue_faces([0, 0, 1], axes, 10)

    def test_invisible_cubic_and_reversible_carries(self):
        axes = list(symbols('x y z'))
        x, y, z = axes
        surface = x*y + 2*y*z + 3*z*x
        for extra in (-3, 0, 7):
            grid = surface + extra*x*y*z + (10-x-y-z)*(x-y)**2
            self.assertEqual(hidden_part(grid, surface, axes, 10), extra)
            for face, raw in zip(axes, (2*y*z, 3*z*x, x*y)):
                self.assertEqual(on_face(grid, axes, face, 10), on_face(raw, axes, face, 10))

    def test_second_layer_threshold_in_three_directions(self):
        x, y = symbols('x y')
        z = 10-x-y
        axes = (x,y,z)
        diagonal = Poly((x*y*z)**2, x,y)
        self.assertEqual(diagonal.total_degree(), 6)
        for axis in axes:
            self.assertTrue(diagonal.rem(Poly(axis**2,x,y)).is_zero)
        # The monomials through degree five span the polynomial chart.
        # Stack all three exact remainder maps and verify that their kernel is zero.
        from sympy import Matrix
        columns = []
        for degree in range(6):
            for i in range(degree+1):
                p = Poly(x**i*y**(degree-i),x,y)
                vector = []
                for axis in axes:
                    remainder = p.rem(Poly(axis**2,x,y))
                    vector.extend(remainder.coeff_monomial((j,k-j))
                                  for k in range(6) for j in range(k+1))
                columns.append(vector)
        self.assertEqual(Matrix(columns).rank(),21)
