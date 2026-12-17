"""Check the picture by building actual coordinate grids and squaring their differences."""

from itertools import combinations, product
from pathlib import Path
import subprocess
import sys

from circle import add, complete, cut, sites, square, sweep


def even_words(length):
    """Generate every allowed diagonal of B near (1, 0), from X end to Y end."""
    for bits in product((0, 1), repeat=length):
        if sum(bits) % 2 == 0:
            yield ''.join(map(str, bits))


def diagonal(grid, degree):
    """Read a diagonal from its lower right end toward its upper left."""
    return ''.join(str(grid.get(p, 0)) for p in reversed(list(sites(2, degree))))


def point(words, n):
    """Build the principal point with the indicated B layers and zero remaining B."""
    b = {}
    for j, word in enumerate(words, start=2):
        if len(word) != j+1 or j >= n or set(word) - {'0', '1'}:
            raise ValueError('expected one binary digit per position')
        b.update({(j-i, i): 1 for i, digit in enumerate(word) if digit == '1'})
    a, boundary = complete(b, 2, n)
    assert all(sum(p) > n for p in boundary)
    return a, b


def turn_left(pair, n):
    """Rotate the visible point by one quarter-turn, reducing -B through n layers."""
    a, b = pair
    negative_b, _ = sweep({p: -v for p, v in b.items()}, 2, 2, n)
    return negative_b, a


def view(pair, n):
    """Use the visible digits of both coordinates as the key for one group."""
    return tuple(frozenset(cut(g, n)) for g in pair)


def squared_chord(p, q, n):
    """Compute (A-C)^2 + (B-D)^2, retaining the finite overflow of this calculation."""
    x = add(p[0], q[0], -1)
    y = add(p[1], q[1], -1)
    return sweep(add(square(x), square(y)), 2, 2, n)


def native_chord(executable, p, q, n):
    """Square the two normalized finite differences with the project's C++ probe."""
    fields = []
    for left, right in zip(p, q):
        digits, _ = sweep(add(left, right, -1), 2, 2, n)
        fields.append(str(len(digits)))
        fields.extend(f'{x} {y}' for x, y in digits)
    result = subprocess.run([executable], input=' '.join(fields)+'\n', cwd=executable.parent,
                            text=True, capture_output=True, timeout=5, check=True)
    grid = {}
    for line in result.stdout.splitlines():
        x, y, digit = map(int, line.split())
        grid[x, y] = digit
    return cut(grid, n)


def check_picture(executable):
    """Check the four points, all six edges and every split through four layers."""
    letters = list(even_words(3))
    corners = {w: point([w], 8) for w in letters}
    for word, (a, b) in corners.items():
        assert cut(a, 3) == {(0, 0): 1}
        assert diagonal(b, 2) == word
        print(f'B layer 2 = {word}   A layer 3 = {diagonal(a, 3)}')
    edges = {}
    for u, v in combinations(letters, 2):
        p, q = corners[u], corners[v]
        diff = ''.join(str(int(x != y)) for x, y in zip(u, v))
        assert diff.count('1') == 2
        digits, tail = squared_chord(p, q, 8)
        assert all(sum(k) >= 8 for k in tail)
        assert not cut(digits, 4)
        edges[u, v] = diagonal(digits, 4)
        assert edges[u, v] == '0'.join(diff)
        if executable:
            assert digits == native_chord(executable, p, q, 8)
        print(u, v, 'changed', diff, 'squared chord layers 4 to 6',
              *(diagonal(digits, k) for k in range(4, 7)))
    for triangle in combinations(letters, 3):
        assert len({edges[edge] for edge in combinations(triangle, 2)}) == 3
    if executable:
        print('All six squared chords agree through eight layers with C++ multiplication.')
    points = []
    for w in letters:
        for z in even_words(4):
            p = point([w, z], 8)
            for _ in range(4):
                points.append(p)
                p = turn_left(p, 8)
            assert view(p, 8) == view(point([w, z], 8), 8)
    for n, expected in enumerate((2, 4, 16, 128), start=1):
        groups = {view(p, n) for p in points}
        assert len(groups) == expected
        print(f'{n} layers: {len(groups)} groups')
    for p, q in combinations(points, 2):
        r = next(j for j in range(4) if view(p, j+1) != view(q, j+1))
        digits, _ = squared_chord(p, q, 7)
        assert min(map(sum, digits)) == max(1, 2*r)
    print('All 8,128 pairs have the predicted first occupied layer of the squared chord.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    check_picture(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None)
