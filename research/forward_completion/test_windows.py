import itertools
import random
import unittest
from math import prod

from sympy import Poly, ZZ, expand, symbols

from windows import add, multiply, reciprocal, sites, sweep


def eliminated(grid, base, dimension):
    """Independent exact chart: eliminate one coordinate by the carry polynomial."""
    free = symbols(f'z:{dimension-1}')
    axes = (*free, base - sum(free))
    value = sum(c*prod(x**i for x, i in zip(axes, p)) for p, c in grid.items())
    return Poly(expand(value), *free, domain=ZZ)


def zero_through(grid, base, dimension, depth):
    """Test membership of (base, free coordinates)^depth coefficient by coefficient."""
    return all(int(c) % base**max(depth-sum(p), 0) == 0
               for p, c in eliminated(grid, base, dimension).terms())


class WindowTests(unittest.TestCase):
    def test_window_and_exact_frontier_against_elimination(self):
        rng = random.Random(613)
        for base, d, depth in itertools.product((2, 3, 10), (2, 3, 4), (1, 2, 4)):
            grid = {tuple(rng.randrange(3) for _ in range(d)): rng.randrange(-24,25)
                    for _ in range(8)}
            digits, frontier = sweep(grid, base, d, depth)
            self.assertTrue(all(sum(p) >= depth for p in frontier))
            self.assertTrue(eliminated(add(add(grid, digits, -1), frontier, -1),base,d).is_zero)
            self.assertEqual(zero_through(grid,base,d,depth), not digits)

    def test_small_window_counts_and_unique_classes(self):
        # For b=2, d=3 and depth 2 the eliminated coefficients are mod 4,2,2.
        positions = [p for k in range(2) for p in sites(3,k)]
        classes = set()
        for digits in itertools.product(range(2), repeat=len(positions)):
            polynomial = eliminated(dict(zip(positions, digits)),2,3)
            classes.add(tuple(int(polynomial.coeff_monomial(p)) % modulus
                              for p, modulus in [((0,0),4),((1,0),2),((0,1),2)]))
        self.assertEqual(len(classes), 16)

    def test_reciprocal_compatible_across_depths(self):
        for d in (2,3):
            origin = (0,)*d
            first = (1,)+(0,)*(d-1)
            for base, a in ((2,3),(6,5),(10,3),(10,-7)):
                denominator = {origin:a,first:-2}
                old = {}
                for n in range(1,6):
                    q, tail = reciprocal(denominator,base,d,n)
                    self.assertEqual({p:v for p,v in q.items() if sum(p)<n-1},old)
                    residue = add({origin:1},multiply(denominator,q),-1)
                    self.assertTrue(zero_through(residue,base,d,n))
                    self.assertTrue(eliminated(add(residue,tail,-1),base,d).is_zero)
                    old = q
        with self.assertRaises(ValueError):
            reciprocal({(0,0,0):2},10,3,4)

    def test_nonzero_grids_with_zero_product(self):
        for n in range(1,7):
            # Idempotent congruent to 0 mod 5^n and 1 mod 2^n.
            e = 5**n * pow(5**n,-1,2**n)
            origin = (0,0,0)
            left, _ = sweep({origin:e},10,3,n)
            right, _ = sweep({origin:1-e},10,3,n)
            self.assertEqual((left[origin],right[origin]), (5,6))
            self.assertTrue(zero_through(multiply(left,right),10,3,n))
            self.assertTrue(zero_through(add(multiply(left,left),left,-1),10,3,n))
