# Astra
"""Sweep the decimal third along lines of constant transverse coordinates.

Each line stores all decimal places. Two previously finished transverse lines
supply incoming carries. Coefficients are obtained by successive ratios within
a line. There is no import from the fraction studies.
"""
from math import comb
from pathlib import Path

SIDE = 81
PLACES = 486
OUTPUT = Path(__file__).resolve().parents[2] / "build/primer"


def sweep():
    """Record digits of the observation cube in (s,i,j) order, as digit + 4."""
    packed = bytearray(SIDE ** 3)
    zero_line = [0] * PLACES
    previous_strip = [zero_line] * SIDE
    for i in range(SIDE):
        strip = []
        for j in range(SIDE):
            degree = i + j
            coefficient = (-1) ** degree * comb(degree, i) * comb(PLACES - 1 + degree, degree)
            left = strip[j - 1] if j else zero_line
            back = previous_strip[j]
            outgoing = [0] * PLACES
            deeper = 0
            for s in range(PLACES - 1, -1, -1):
                # Transverse feeders into place s come from place s+1.
                transverse = left[s + 1] + back[s + 1] if s + 1 < PLACES else 0
                deeper, offset = divmod(3 * coefficient + deeper + transverse + 4, 10)
                outgoing[s] = deeper
                if s < SIDE:
                    packed[(s * SIDE + i) * SIDE + j] = offset
                if s:
                    coefficient = coefficient * s // (s + degree)
            strip.append(outgoing)
        previous_strip = strip
    return packed


def main():
    """Count nonzero digits and small extra digits in each nested cube."""
    packed = sweep()
    for k in range(1, 5):
        side = 3 ** k
        digits = [packed[(s * SIDE + i) * SIDE + j] - 4
                  for s in range(side) for i in range(side) for j in range(side)]
        extras = digits.count(-1) + digits.count(1)
        occupied = len(digits) - digits.count(0)
        print(f"side {side}: {occupied} occupied, {extras} of magnitude one")
        assert occupied - extras == 10 ** k and extras == (10 ** k - 1) // 9
    assert packed[(2 * SIDE + 1) * SIDE + 1] == 5
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / "independent-cube.bin").write_bytes(packed)


if __name__ == "__main__":
    main()
