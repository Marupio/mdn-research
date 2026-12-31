"""Exact slab lifetimes and a check of the adjacent-plane amplification bound."""
from collections import defaultdict
from fractions import Fraction
from math import comb
from carries import advance


def slab_step(front, ceiling):
    """Return the new (x,z) counts, discarding children strictly above the slab."""
    result = defaultdict(int)
    for (x, z), amount in front.items():
        pairs = amount // 2
        if pairs:
            result[x + 1, z] += pairs
            result[x, z] += pairs
            if z < ceiling:
                result[x, z + 1] += pairs
    return dict(result)


def last_arrivals(seed, ceiling, cutoff):
    """Find a certified last layer for each slab that empties before cutoff."""
    last = [-1] * (ceiling + 1)
    front = {(0, 0): seed}
    reference = {(0, 0, 0): seed}
    for n in range(cutoff + 1):
        if not front:
            print(f"Slab through z={ceiling} is empty at layer {n}.")
            return last
        if n <= 32:
            assert {(x, z): v for (x, y, z), v in reference.items() if z <= ceiling} == front
            _, reference = advance(reference, 2)
        if seed == 12 and ceiling == 5 and n == 11472:
            assert front == {(5733, 5): 1, (5734, 5): 1}
        for k in range(min(z for x, z in front), ceiling + 1):
            last[k] = n
        front = slab_step(front, ceiling)
    raise RuntimeError(f"Slab still occupied at the cutoff {cutoff}.")


def check_block(pile, time, height):
    """Compare the middle arrival on a target plane to the linear rounding bound."""
    front = {(0, 0): pile}
    errors = [Fraction(0)] * (height + 1)
    for _ in range(time):
        front = slab_step(front, height)
        errors = [errors[0] + 1] + [
            errors[j] + errors[j-1]/2 + Fraction(3, 2) for j in range(1, height + 1)
        ]
    x = (time - height) // 2
    actual = front.get((x, height), 0)
    divisible = Fraction(pile * comb(time, height) * comb(time - height, x), 2**time)
    assert 0 <= divisible - actual <= errors[height]
    return actual


if __name__ == "__main__":
    last = last_arrivals(12, 5, 50000)
    print("Last occupied layer for slabs z<=0 through z<=5:", last)
    assert last == [7, 14, 29, 84, 505, 11472]
    assert check_block(12, 9, 3) == 27
    for seed, time in ((64, 9), (1024, 31), (16384, 127)):
        for height in (1, 2):
            result = check_block(seed, time, height)
            print(f"{seed} gives {result} at z={height} after {time} steps.")
