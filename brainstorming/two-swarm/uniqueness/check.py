"""Exhaustive necessary conditions on gap residues, with no maximum layer."""
from itertools import permutations


def columns():
    """Represent gaps >=3 by the smallest such integer in their class mod 12."""
    for high in range(15):
        for low in range(min(high, 1)+1):
            yield from sorted(set(permutations((0, 0, low, high))))


def corner(a, rows, signs):
    """Test the first three layers at the corner opposite a."""
    b, c = (a+1) % 3, (a+2) % 3

    def pos(i, axis):
        return sum(rows[i])//2 - rows[i][axis]

    def phase(i):
        return (pos(i, b) + 3*(signs[i] < 0)) % 6

    def growth(i, j, axis):
        # Can the exponent difference i minus j increase on lifting?
        return rows[j][axis] >= 3 or any(rows[i][u] >= 3 for u in range(3) if u != axis)

    def positive(i, j, axis):
        return pos(i, axis) > pos(j, axis) or growth(i, j, axis)

    first = [i for i in range(4) if rows[i][a] == 0]
    phases = set(map(phase, first))
    if len(phases) == 1:
        return False
    for v in phases:
        offsets = {(u-v) % 6 for u in phases}
        if max(offsets) <= 3 and offsets.intersection({1, 2}):
            return False
    second = [i for i in range(4) if rows[i][a] == 1]
    if len(first) != 2 or len(second) != 1:
        return True
    i, j = first
    k, = second
    direction = (phase(k)-phase(i)) % 6
    gap = pos(i, a)-pos(j, a)
    if direction in (2, 5):
        return (gap % 6 == 0 and (gap <= 0 or growth(j, i, a))
                and (gap >= 0 or growth(i, j, a))
                and positive(i, j, b if direction == 2 else c))
    if direction in (3, 4):
        i, j = j, i
        direction -= 3
    if direction == 0:
        b, c = c, b
    # i is B, j is A, k is C in the note.
    if not positive(i, j, a) or not positive(i, j, b) or rows[i][c] <= rows[j][c]:
        return False
    if max(row[a] for row in rows) > 2:
        if not positive(k, j, b):
            return False
        gap = pos(i, a)-pos(j, a)
        large = gap % 6 not in (1, 2) or (gap >= 3 and not growth(j, i, a))
        if large and not positive(k, j, a):
            return False
    return True


def candidates():
    """Sort columns by multiset, then rows lexicographically, then fix first sign."""
    cols = list(columns())
    for x in cols:
        if tuple(sorted(x)) != x:
            continue
        for y in cols:
            if x > tuple(sorted(y)):
                continue
            for z in cols:
                if sorted(y) > sorted(z):
                    continue
                rows = list(zip(x, y, z))
                if rows != sorted(rows) or len(set(rows)) < 4:
                    continue
                if len({sum(r) % 2 for r in rows}) != 1:
                    continue
                for signs in [(1,1,-1,-1), (1,-1,1,-1), (1,-1,-1,1)]:
                    if not any(all(not any(r[a] for r in rows) or any(signs[i] == s and r[a] for i, r in enumerate(rows))
                                   for a in range(3)) for s in [1, -1]):
                        continue
                    if all(corner(a, rows, signs) for a in range(3)):
                        yield rows, signs


if __name__ == '__main__':
    # Control: 24XYZ versus 6 sum X²Y². Each minimum order is 2.
    control = [(0,0,0), (0,0,2), (0,2,0), (2,0,0)]
    assert all(corner(a, control, (1,-1,-1,-1)) for a in range(3))
    result = list(candidates())
    assert result == [([(0,0,2), (0,1,1), (0,2,0), (10,0,0)], (1,-1,1,-1))]
    print("Control passed. Before final triple tie test:", result)
