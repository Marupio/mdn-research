"""Test the finite end patterns that certify the capped ribbon family."""

from carries import advance

PROFILE = (1, 2, 2, 1)


def ribbon(last_z):
    """Pair counts on layer zero for a ribbon with 0 <= z <= last_z."""
    pairs = {}
    for z in range(last_z + 1):
        for h, amount in enumerate(PROFILE):
            if (h - z) % 2 == 0:
                x = (h - z) // 2
                pairs[x, -x - z, z] = amount
    return pairs


def next_pairs(pairs):
    """Compute the incoming front and its next pair counts."""
    incoming = advance({p: 2*v for p, v in pairs.items()}, 2)[1]
    return incoming, {p: v//2 for p, v in incoming.items() if v >= 2}


def translate(pairs):
    """Shift the whole firing grid by (1,1,1)."""
    return {(x+1,y+1,z+1): v for (x,y,z), v in pairs.items()}


def ancestry_windows(last_z):
    """Encode the z mask and parity at every location in reach after three steps."""
    return {(z % 2, tuple(0 <= z-i <= last_z for i in range(4)))
            for z in range(last_z+4)}


def verify():
    """Verify every distinct boundary window and both parities of the interior."""
    for h in range(-1, 5):
        neighbours = sum(PROFILE[j] for j in (h-1, h, h+1) if 0 <= j < 4)
        expected = PROFILE[h] if 0 <= h < 4 else 0
        assert neighbours // 2 == expected
    for last_z in range(1, 9):
        start = pairs = ribbon(last_z)
        for phase in range(3):
            incoming, pairs = next_pairs(pairs)
            assert sum(incoming.values()) == 9*(last_z+1)
            assert max(incoming.values()) <= 5
        assert pairs == translate(start)
        print(f"{last_z+1:2} rows, {9*(last_z+1):2} arrivals per layer, full translated return")
    # From length 8 onward any further two rows change only the number of
    # interior windows. Both endpoint masks retain their z parities.
    for last_z in (7, 8):
        assert ancestry_windows(last_z+2) == ancestry_windows(last_z)


if __name__ == "__main__":
    verify()
