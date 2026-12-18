"""Compare limiting digits of the three-axis decimal X third with finite carry sweeps."""

from math import comb

import numpy as np


def centred(values):
    """Return the representatives -1, 0, 1 modulo three."""
    return (values + 1) % 3 - 1


def multinomial_residues(side):
    """Signed multinomials for 0 <= s <= side and 0 <= y,z < side, using ternary digits."""
    one_place = np.zeros((3, 3, 3), dtype=np.int8)
    for a, b, c in np.ndindex(one_place.shape):
        total = a + b + c
        if total < 3:
            one_place[a, b, c] = centred(comb(total, a) * comb(b+c, b))
    s, y, z = np.ogrid[:side+1, :side, :side]
    out = np.ones((side+1, side, side), dtype=np.int8)
    factor = 1
    while factor <= side:
        out *= one_place[(s//factor)%3, (y//factor)%3, (z//factor)%3]
        factor *= 3
    return out * (1 - 2*((y+z)%2)).astype(np.int8)


def third_cube(side):
    """Return core residues and actual limiting carried digits in place/row/row coordinates."""
    residues = multinomial_residues(side)
    feed = residues[1:].copy()
    feed[:, 1:, :] += residues[1:, :-1, :]
    feed[:, :, 1:] += residues[1:, :, :-1]
    core = residues[:-1]
    assert np.array_equal(centred(feed), core)
    return core, (10*core - feed)//3


def finite_cube(side, places, base=10, low=-4, denominator=3):
    """Sweep a prefix of 1/denominator whose expansion repeats a single digit."""
    if denominator < 1 or (base-1) % denominator:
        raise ValueError("the denominator must divide base minus one")
    if places < side:
        raise ValueError("the input must cover the requested cube")
    input_digit = (base-1)//denominator
    ranks = np.add.outer(np.arange(side), np.arange(side))
    row_choices = np.array([[comb(y+z, y) * (-1)**(y+z)
                             for z in range(side)] for y in range(side)], dtype=object)
    next_carry = np.zeros((side, side), dtype=object)
    result = np.empty((side, side, side), dtype=np.int8)
    for s in reversed(range(places)):
        weights = np.array([comb(s+t, t) for t in range(2*side-1)], dtype=object)
        input_grid = input_digit * weights[ranks] * row_choices
        incoming = input_grid + next_carry
        incoming[1:, :] += next_carry[:-1, :]
        incoming[:, 1:] += next_carry[:, :-1]
        next_carry = (incoming - low)//base
        if s < side:
            result[s] = incoming - base*next_carry
    return result


def certified_prefix(side):
    """Choose a prefix long enough to settle an entire side-cube at its common ternary barrier."""
    power = 1
    while power <= max(side, 2*(side-1)):
        power *= 3
    barrier = power-1
    # 3^(barrier+2(side-1)) bounds every multinomial on the observed barrier.
    return barrier + len(str(3**(barrier+2*(side-1)))) + 1


def verify():
    """Check finite prefixes, both unity-plane sections, the local exception and exact counts."""
    from fractals import thirds_digit
    for scale in range(1, 5):
        side = 3**scale
        core, digits = third_cube(side)
        places = certified_prefix(side)
        carried = finite_cube(side, places)
        assert np.array_equal(digits, carried)
        face = np.array([[thirds_digit(s+1, i) for i in range(side)] for s in range(side)])
        assert np.array_equal(digits[:, :, 0], face) and np.array_equal(digits[:, 0, :], face)
        assert digits[2, 1, 1] == 1 and core[2, 1, 1] == 0
        core_count = np.count_nonzero(core)
        extras = np.count_nonzero((core == 0) & (digits != 0))
        assert core_count == 10**scale and extras == (10**scale-1)//9
        assert np.count_nonzero(digits) == core_count + extras
        if side == 9:
            assert np.count_nonzero(carried == 1) == 8
            assert set(map(tuple, np.argwhere(carried == -1))) == {(8, 1, 4), (8, 4, 1), (8, 4, 4)}
            print("Fable's side-9 sign prediction: eight +1 cells and all three named -1 cells.")
        print(f"side {side}: {places} decimal places, {2*side-1} cascade terms, "
              f"{digits.size:,} matching digits, {core_count:,} core + {extras:,} extra.")
    print("Limits match the 2D third on both y=0 and z=0. Cell (-5,1,1) is +1.")
    core, decimal = third_cube(27)
    base_seven = finite_cube(27, 220, base=7, low=-3)
    assert np.array_equal(base_seven, decimal - core)
    assert np.array_equal(base_seven != 0, decimal != 0)
    print("Base-seven control: all 19,683 digits match the prediction; occupied cells unchanged.")


if __name__ == "__main__":
    verify()
