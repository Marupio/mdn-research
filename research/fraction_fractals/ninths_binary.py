"""Compare decimal ninths and an exact binary tetrahedron in fractional grid coordinates."""

from collections import Counter
from math import comb

import numpy as np

from thirds_3d import finite_cube


def coefficient(s, i, j):
    """Signed cascade coefficient at decimal place s+1 and transverse rows i,j."""
    if min(i, j) < 0:
        return 0
    return (-1)**(i+j) * comb(s+i+j, i+j) * comb(i+j, i)


def barrier_and_prefix(side):
    """A common pinning section and a safe finite decimal prefix for the cube."""
    power = 1
    while power <= max(side, 2*(side-1)):
        power *= 3
    barrier = 3*power-1
    places = barrier + len(str(3**(barrier+2*(side-1)))) + 1
    return barrier, places


def factorial_tables(limit):
    """Tabulate the power of three and the remaining unit mod nine of each factorial."""
    val = np.zeros(limit+1, dtype=int)
    unit = np.ones(limit+1, dtype=int)
    for n in range(1, limit+1):
        factor = n
        val[n] = val[n-1]
        while factor % 3 == 0:
            val[n] += 1
            factor //= 3
        unit[n] = unit[n-1] * factor % 9
    inverse = np.array([pow(int(u), -1, 9) for u in unit])
    return val, unit, inverse


def feeders(plane):
    """Add the three feeder entries, with absent transverse rows contributing zero."""
    total = plane.copy()
    total[1:, :] += plane[:-1, :]
    total[:, 1:] += plane[:, :-1]
    return total


def ninth_cube(side):
    """Return coefficient residues, selected carry residues, digits and certified blanks."""
    barrier, _ = barrier_and_prefix(side)
    i, j = np.ogrid[:side, :side]
    val, unit, inverse = factorial_tables(barrier+2*(side-1))
    row_inverse = (1-2*((i+j)%2)) * inverse[i] * inverse[j]
    row_val = val[i] + val[j]
    powers = np.array([1, 3, 0])

    residue = np.zeros((side, side), dtype=int)
    residue[0, 0] = 1
    parent_core = residue != 0
    shape = (side, side, side)
    raw = np.empty(shape, dtype=np.int8)
    selected = np.empty(shape, dtype=np.int8)
    digits = np.empty(shape, dtype=np.int8)
    blank = np.empty(shape, dtype=bool)
    for s in reversed(range(barrier)):
        n = s+i+j
        valuation = val[n] - val[s] - row_val
        a = powers[np.minimum(valuation, 2)] * unit[n] * inverse[s] * row_inverse % 9
        total = feeders(residue)
        residue = a - 9*((10*a - total + 36)//90)
        if s < side:
            raw[s] = a
            selected[s] = residue
            digits[s] = (10*residue - total)//9
            blank[s] = (a == 0) & (feeders(parent_core.astype(int)) == 0)
        parent_core = a != 0
    return raw, selected, digits, blank


def divisible_by_nine(s, i, j):
    """Test a multinomial for divisibility by nine by counting ternary carry units."""
    if i < 0 or j < 0:
        return True
    carry = 0
    units = 0
    while s or i or j or carry:
        carry = (s%3 + i%3 + j%3 + carry)//3
        units += carry
        if units >= 2:
            return True
        s, i, j = s//3, i//3, j//3
    return False


def guaranteed_blank(s, i, j):
    """Certify a blank digit of a ninth by testing four coordinates independently."""
    return (divisible_by_nine(s, i, j) and divisible_by_nine(s+1, i, j)
            and divisible_by_nine(s+1, i-1, j) and divisible_by_nine(s+1, i, j-1))


def binary_product(scales):
    """Convolve the four-term factors over the integers in physical Laurent exponents."""
    product = Counter({(-1, 0, 0): 1})
    for k in range(scales):
        d = 2**k
        shifts = [(0, 0, 0), (-d, 0, 0), (-d, d, 0), (-d, 0, d)]
        next_product = Counter()
        for (x, y, z), value in product.items():
            for dx, dy, dz in shifts:
                next_product[x+dx, y+dy, z+dz] += value
        product = next_product
    return product


def binary_mask(side):
    """The odd-multinomial tetrahedron in a cube of place and row indices."""
    s, i, j = np.ogrid[:side, :side, :side]
    return ((s&i) | (s&j) | (i&j)) == 0


def terminating_section(side):
    """Expand a single fractional digit on its own layer by the signed Pascal recurrence."""
    section = np.zeros((side, side), dtype=object)
    section[0, 0] = 1
    for i, j in np.ndindex(section.shape):
        if i:
            section[i, j] -= section[i-1, j]
        if j:
            section[i, j] -= section[i, j-1]
    return section


def verify():
    """Compare the proved ninths limit, the blank test and the binary product to controls."""
    for scale in range(1, 5):
        side = 3**scale
        barrier, places = barrier_and_prefix(side)
        raw, selected, digits, blank = ninth_cube(side)
        carried = finite_cube(side, places, denominator=9)
        assert np.array_equal(digits, carried)
        core = raw != 0
        occupied = digits != 0
        assert not np.any(blank & occupied)
        marked = (raw >= 2) & (raw <= 7)
        assert np.all(occupied[marked])
        for s in range(side-1):
            assert np.all(~core[s] | occupied[s] | (feeders(occupied[s+1].astype(int)) > 0))
        count = 10**scale + 16*10**(scale-1)
        if scale > 1:
            count += 64*(scale-1)*10**(scale-2)
        assert count == np.count_nonzero(core)
        extra = occupied & ~core
        missing = core & ~occupied
        print(f"side {side}, barrier {barrier}, prefix {places}: core {count}, "
              f"extra {extra.sum()}, missing {missing.sum()}, occupied {occupied.sum()}, "
              f"certified blanks {blank.sum()}/{(~occupied).sum()}, "
              f"certified occupied {marked.sum()}", flush=True)
        if side == 27:
            for s, i, j in np.ndindex(core.shape):
                assert raw[s, i, j] == coefficient(s, i, j) % 9
                assert blank[s, i, j] == guaranteed_blank(s, i, j)
            print("missing:", np.argwhere(missing).tolist())
            print("extra digits:", np.unique(digits[extra], return_counts=True))
            assert digits[:9, 1, 0].tolist() == [-1, -2, -4, 5, 4, 3, 2, 1, 0]
            for cell in ((3, 0, 12), (3, 0, 11), (2, 0, 12), (2, 2, 2)):
                s, i, j = cell
                parents = [(s+1, i, j), (s+1, i-1, j), (s+1, i, j-1)]
                terms = [coefficient(*p) for p in parents]
                incoming = [(a-int(selected[p]))//9 if min(p) >= 0 else 0
                            for a, p in zip(terms, parents)]
                load = coefficient(*cell) + sum(incoming)
                assert load-10*((load+4)//10) == digits[cell]
                print(f"{cell}: raw {coefficient(*cell)}, parents {terms}, "
                      f"incoming {incoming}, load {load}, digit {digits[cell]}")
    for scales in range(1, 7):
        side = 2**scales
        product = binary_product(scales)
        mask = binary_mask(side)
        chart = {(-1-s-i-j, i, j) for s, i, j in np.argwhere(mask)}
        assert set(product) == chart and set(product.values()) == {1}
        assert len(chart) == 4**scales
        if side <= 16:
            for cell in np.ndindex(mask.shape):
                assert mask[cell] == coefficient(*cell) % 2
        print(f"binary side {side}: {len(chart)} unit coefficients, zero mismatches")
    mask = binary_mask(16)
    for places in (24, 48, 96):
        bits = finite_cube(16, places, base=2, low=0, denominator=1)
        assert np.all(bits[:, 0, 0] == 1) and np.all(bits[:, 1, 0] == 0)
        assert mask[0, 1, 0] and bits[0, 1, 0] == 0
    section = terminating_section(27)
    assert np.array_equal(section[:16, :16] % 2, mask[0])
    decimal_tenth = (section + 4) % 10 - 4
    print(f"terminating decimal 0.1: {np.count_nonzero(decimal_tenth)}/729 "
          "occupied on its first fractional layer")
    half = finite_cube(3, 48, base=5, low=-2, denominator=2)
    assert coefficient(1, 0, 1) == -2 and half[1, 0, 1] == -1
    print("base-five half, 48 places: (1,0,1) has even coefficient -2 and digit -1")


if __name__ == "__main__":
    verify()
