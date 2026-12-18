"""Exact products of three finite directional fractions, with all endpoints."""

from itertools import combinations_with_replacement, permutations
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.carry_geometry.carries import advance, capacity
from research.forward_completion.windows import add, multiply


def fraction(axis, terms):
    """Expand b⁻¹ about one axis for the specified number of geometric terms."""
    other, last = [i for i in range(3) if i != axis]
    grid = {}
    for k in range(terms):
        for i in range(k + 1):
            cell = [0, 0, 0]
            cell[axis] = -k - 1
            cell[other], cell[last] = i, k - i
            grid[tuple(cell)] = (-1)**k * comb(k, i)
    return grid


def triple(a, b, c):
    """Convolve the X, Y and Z entries at their respective cutoffs."""
    return multiply(multiply(fraction(0, a), fraction(1, b)), fraction(2, c))


def advance_signed(front):
    """Carry like-signed pairs and cancel opposite arrivals at each child."""
    pos = {p: a for p, a in front.items() if a > 0}
    neg = {p: -a for p, a in front.items() if a < 0}
    _, pos_out = advance(pos, 2)
    _, neg_out = advance(neg, 2)
    return add(pos_out, neg_out, -1)


def orbit(*entries):
    """Expand a symmetric frontier given once per permutation orbit."""
    return {q: amount for point, amount in entries for q in permutations(point)}


def layer(front, steps):
    """Get the complete incoming frontier after a fixed number of binary sweeps."""
    for _ in range(steps):
        front = advance_signed(front)
    return front


def check_traveller():
    """Check the three-term product against the full known travelling front of eight."""
    start = layer(triple(3, 3, 3), 3)
    expected = orbit(((-1, -1, 2), 1), ((-1, 0, 1), 3), ((0, 0, 0), 6))
    assert start == expected
    one_cycle = layer(start, 3)
    shifted = {(x+1, y+1, z+1): v for (x, y, z), v in start.items()}
    assert one_cycle == shifted == layer({(0, 0, 0): 8}, 3)
    inside = layer(one_cycle, 3)
    assert all(min(p) > 0 for p in inside)
    print("Three terms, layer 0:", sorted(start.items()))
    print("Layer 3 is the complete layer-3 frontier of eight.")
    print("Layer 6 lies strictly beyond all three unity planes.")


def check_binary():
    """Check the small cutoffs and the initial cases of the general growth bound."""
    assert triple(1, 1, 1) == {(-1, -1, -1): 1}
    assert not layer(triple(1, 1, 1), 1)
    two = triple(2, 2, 2)
    assert two == orbit(((-2, -2, 1), 1), ((-2, -1, 0), -1), ((-1, -1, -1), 2))
    assert layer(two, 1) == orbit(((-1, -1, 0), 1))
    assert not layer(two, 2)
    print("One and two terms settle. At two terms the cell (-1,-1,-1) fires once.")
    check_traveller()

    for terms, scale, expected in [(2, 12, -21), (4, 1, -102)]:
        front = {p: scale*v for p, v in triple(terms, terms, terms).items()}
        reached = layer(front, 6)
        assert max(reached.values()) < 0 and reached[1, 1, 1] == expected
        print(f"{terms} terms × {scale}, layer 3: all arrivals negative,"
              f" centre {expected}, absolute total {-sum(reached.values())}.")
    for terms, scale in [(3, 12), (4, 12), (5, 1)]:
        balance = scale * sum(triple(terms, terms, terms).values())
        bound = capacity(3*terms-3, 2, 3)
        assert abs(balance) > bound
        print(f"{terms} terms × {scale}: initial balance {balance}, capacity {bound}.")


def check_centre():
    """Print the lowest central cell, checking its parity and the signed layer sum."""
    print("terms | raw coefficient at (-1,-1,-1) | decimal residue")
    for terms in range(1, 17):
        grid = triple(terms, terms, terms)
        centre = grid.get((-1, -1, -1), 0)
        assert centre % 2 == terms % 2
        assert sum(grid.values()) == ((1 - (-2)**terms)//3)**3
        assert all(sum(p) == -3 for p in grid)
        print(terms, centre, centre % 10, sep=" | ")


def certificate(front, k):
    """Return a decisive layer and evidence for extinction, exponential growth or a three-step return."""
    recent = []
    for step in range(31):
        if not front:
            return "settles", step, 0
        balance = sum(front.values())
        if abs(balance) > capacity(k + step, 2, 3):
            return "grows", step, balance
        if len(recent) == 3:
            shifted = {(x+1, y+1, z+1): v for (x, y, z), v in recent.pop(0).items()}
            if shifted == front:
                return "travels", step, balance
        recent.append(front)
        front = advance_signed(front)
    raise ArithmeticError("No decisive certificate within 30 steps")


def check_short_triples():
    """Exhaust the triples below the analytic k >= 12 bound for both input scales."""
    for scale in (1, 12):
        counts = {"settles": 0, "travels": 0, "grows": 0}
        for a, b, c in combinations_with_replacement(range(1, 13), 3):
            k = a + b + c - 3
            if k >= 12:
                continue
            raw = triple(a, b, c)
            result, step, value = certificate({p: scale*v for p, v in raw.items()}, k)
            counts[result] += 1
            print(f"scale {scale:2} terms {a:2} {b:2} {c:2} {result:7} step {step:2} balance {value}")
        expected = (13, 4, 66) if scale == 1 else (0, 0, 83)
        assert (counts["settles"], counts["travels"], counts["grows"]) == expected
        print("Scale", scale, counts)


if __name__ == "__main__":
    check_binary()
    check_centre()
    check_short_triples()
