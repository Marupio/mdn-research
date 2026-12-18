"""Return both mirrored walks to balance by adding the same forward time.

The input to repair is the tuple of coefficients of the common drift E(L),
L = XY. The result is a number of ordinary ticks and one finite list of
cells to add to each walk. A symmetric walk already has equal readings
and can still have drift.
"""

from collections import Counter

from interior import moments, split


def children(row):
    """Carry a layer once, retaining only its outgoing counts in X-first order."""
    half = [0]+[count//2 for count in row]+[0]
    return [x+y for x, y in zip(half, half[1:])]


def positive(steps, even):
    """Find a finite nonnegative representation of steps-E, or return None.

    Settled ones cannot be spent again. A frontier surviving forever must
    shed infinitely many ones. See the termination argument in the note.
    """
    assert sum(even) == 0
    row = [steps]
    used = []
    layer = 0
    last = 2*(len(even)-1)
    while layer <= last or any(row):
        if layer <= last and layer % 2 == 0:
            row[layer//2] -= even[layer//2]
        if layer >= last and min(row) >= 0:
            # Keep this whole positive frontier. Fully carrying a large ordinary
            # integer can produce an enormous grid with the same step count.
            for j, c in enumerate(row):
                used.extend([(layer-j, j)]*c)
            break
        used.extend((layer-j, j) for j, c in enumerate(row) if c % 2)
        if len(used) > steps:
            return None
        if layer >= last and (row[0] < 0 or row[-1] < 0):
            return None
        row = children(row)
        layer += 1
    assert len(used) == steps
    return used


def repair(even):
    """Minimise the common step count. Extra ordinary steps preserve feasibility."""
    low = max(0, even[0])-1
    high = sum(max(c, 0)*4**j for j, c in enumerate(even))
    while low+1 < high:
        trial = (low+high)//2
        if positive(trial, even) is None:
            low = trial
        else:
            high = trial
    result = positive(high, even)
    assert result is not None
    return high, result


def arrival(i, j):
    """First ordinary tick sending any incoming copy to (i,j), before local carry."""
    low, high = 0, 1 << (i+j)
    while low+1 < high:
        trial = (low+high)//2
        row = [trial]
        for _ in range(i+j):
            row = children(row)
        if row[j]:
            high = trial
        else:
            low = trial
    return high


def check_repairs(limit):
    """Compare the arrival rule with signed settling. Recheck in J-coordinates."""
    cases = 0
    for n in range(limit+1):
        for j in range(n//2+1):
            i = n-j
            even, _ = split(i, j)
            length, cells = repair(even)
            assert length+1 == arrival(i-int(i > j), j)
            check = Counter()
            for (x, y), weight in Counter(cells+[(i, j)]).items():
                for r, c in enumerate(moments(x, y)):
                    check[r] += weight*c
            assert check[0] == length+1
            assert all(not c for r, c in check.items() if r and r % 2 == 0)
            assert all(check[r] == c for r, c in enumerate(moments(i, j)) if r % 2)
            assert all(not c for r, c in check.items() if r % 2 and r > n)
            cases += 1
    assert repair((-1, 1)) == (3, [(2, 0), (1, 1), (0, 2)])
    print('First arrivals matched', cases, 'pairs including central cells, layers 0 to', limit)


def drifts(depth):
    """Count all binary words by E, then remove exactly the symmetric words.

    Occupy each cell zero or one time. Symmetric words must add cells
    in reflected pairs, with one copy at central cells.
    """
    size = (depth+1)//2
    words = Counter({(0,)*size: 1})
    symmetric = words.copy()
    for layer in range(depth):
        for j in range(layer+1):
            i = layer-j
            e, _ = split(i, j)
            e += (0,)*(size-len(e))
            for table, weight in ((words, 1), (symmetric, 2 if i > j else int(i == j))):
                if weight:
                    shifted = {tuple(u+weight*v for u, v in zip(key, e)): count
                               for key, count in table.items()}
                    table.update(shifted)
    assert sum(words.values()) == 1 << (depth*(depth+1)//2)
    assert sum(symmetric.values()) == 1 << sum(n//2+1 for n in range(depth))
    return words-symmetric


def census(depth):
    """Verify the worst time and the number of cases at that time."""
    counts = Counter()
    for even, count in drifts(depth).items():
        length, _ = repair(even)
        assert (length-even[0]) % 4 == 0
        assert not length or positive(length-1, even) is None
        counts[length] += count
    worst = max(counts)
    print('Time layers', depth, 'distinct mirrored words', sum(counts.values()),
          'already balanced', counts[0], 'maximum correction', worst, 'cases', counts[worst])
    if depth >= 4:
        assert worst == 2**depth-2*depth and counts[worst] == 4
    if depth == 6:
        assert counts[0] == 2012


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_repairs(15)
    for depth in range(2, 8):
        census(depth)
