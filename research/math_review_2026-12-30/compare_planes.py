"""Compare the 3D seed's actual deliveries with one 2D pile of equal mass."""

from collections import Counter
from pathlib import Path


def sweep(inputs, keep_deliveries=False):
    """Sweep finite nonnegative (x,y) inputs to extinction. Return work and optional upward grid."""
    scheduled = {}
    for (x, y), count in inputs.items():
        assert x >= 0 and y >= 0 and count > 0
        scheduled.setdefault(x + y, Counter())[x] += count
    row = Counter()
    sent = {}
    work = settled = end_moment = layer = 0
    while scheduled or row:
        if not row:
            layer = min(scheduled)
        row.update(scheduled.pop(layer, {}))
        following = Counter()
        for x, value in row.items():
            pairs, digit = divmod(value, 2)
            settled += digit
            end_moment += layer * digit
            if pairs:
                work += pairs
                following[x] += pairs
                following[x + 1] += pairs
                if keep_deliveries:
                    sent[x, layer - x] = pairs
        row = following
        layer += 1
    assert settled == sum(inputs.values())
    start_moment = sum((x + y) * v for (x, y), v in inputs.items())
    assert end_moment - start_moment == 2 * work
    return work, sent


def main():
    """Check a small example, then compare the first six planes with archived totals."""
    work, sent = sweep({(0, 0): 4}, True)
    assert work == 5 and sent == {(0, 0): 2, (0, 1): 1, (1, 0): 1, (1, 1): 1}
    assert sweep(sent)[0] == 4 and sweep({(0, 0): 5})[0] == 5
    archive = Path(__file__).resolve().parents[2] / 'brainstorming/carry-operators/frontier/planes.txt'
    records = archive.read_text().splitlines()
    inputs = {(0, 0): 12}
    print('plane  arrivals  actual_work  single_pile_work  relative_difference')
    for z in range(6):
        mass = sum(inputs.values())
        actual, inputs = sweep(inputs, keep_deliveries=z < 5)
        isolated, _ = sweep({(0, 0): mass})
        seed, index, recorded_mass, _, _, upward = map(int, records[z].split())
        assert (seed, index, recorded_mass, upward) == (12, z, mass, actual)
        print(z, mass, actual, isolated, f'{(actual-isolated)/isolated:+.3%}')


if __name__ == '__main__':
    main()
