import itertools
import unittest

from sympy import Integer, expand, prod

from places import block_swap, carry_class, promote, steps


class CommonArithmeticTests(unittest.TestCase):
    def test_reusing_a_step_and_independent_copy(self):
        f = steps(1)['0']
        row = promote(f, 1, 2)
        column = block_swap(f, 1)
        self.assertNotEqual(carry_class(row-column, 2), 0)
        self.assertNotEqual(carry_class(row*row-row*column, 2), 0)
        self.assertEqual(carry_class(promote(2*f,1,2)-row-row, 2), 0)
        value = (3+f)/(10-f)
        self.assertEqual(carry_class(promote(promote(value,1,2),2,3)-promote(value,1,3),3),0)
        self.assertEqual(carry_class(block_swap(Integer(17),1)-17,2),0)

    def test_block_swap_detects_every_nonconstant_in_a_bounded_family(self):
        x = steps(1)['0']
        for a,b,c in itertools.product(range(-2,3), repeat=3):
            f = a+b*x+c*x*x
            delta = promote(f,1,2)-block_swap(f,1)
            self.assertEqual(carry_class(delta,2)==0,b==c==0)

    def test_only_coincident_events_can_be_associates(self):
        # All nonempty proper subsets of four directions.
        atoms = list(steps(2).values())
        masses = [carry_class(sum(atoms[k] for k in subset),2)
                  for r in range(1,4) for subset in itertools.combinations(range(4),r)]
        self.assertEqual(len(set(masses)),14)
        self.assertTrue(set(masses).isdisjoint({-m for m in masses}))

    def test_crossing_poles_in_every_partition_of_four_cells(self):
        atoms = steps(2)
        row = atoms['00'] + atoms['01']
        col = atoms['00'] + atoms['10']
        checked = 0
        for labels in itertools.product(range(4), repeat=4):
            # Restricted growth strings enumerate each set partition exactly once.
            if labels[0] or any(labels[i] > 1+max(labels[:i]) for i in range(1,4)):
                continue
            mass = [sum(v for v,j in zip(atoms.values(),labels) if j==k)
                    for k in range(max(labels)+1)]
            denominator = carry_class(prod(mass),2)
            x = list(atoms.values())[:-1]
            for item in (row,col):
                if expand(denominator).as_poly(*x).rem(carry_class(item,2).as_poly(*x)) != 0:
                    break
            else:
                self.fail("two intersecting proper events occurred as simultaneous atoms")
            checked += 1
        self.assertEqual(checked,15)
