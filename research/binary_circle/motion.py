"""Fixed turns of the binary forward circle. Run from the repository root."""

from itertools import product
from pathlib import Path
import subprocess
import sys

from check import chart
from circle import add, counts, multiply, sweep
from shape import diagonal, even_words, point, turn_left, view


HOME = ({(0, 0): 1}, {})


def compose(p, q, depth):
    """Return the visible product and both unswept remainders of the finite inputs."""
    a, b = p
    c, d = q
    x = add(multiply(a, c), multiply(b, d), -1)
    y = add(multiply(a, d), multiply(b, c))
    x, tx = sweep(x, 2, 2, depth)
    y, ty = sweep(y, 2, 2, depth)
    return (x, y), (tx, ty)


def panel(n):
    """Quarter-turn, 110, 011, then one new neighbouring pair per layer."""
    yield turn_left(HOME, n)
    for word in ('110', '011'):
        if n >= 3:
            yield point([word], n)
    for j in range(3, n):
        yield point(['0'*(r+1) for r in range(2, j)] + ['11'+'0'*(j-1)], n)


def capacities(n):
    """Largest possible orbit sizes with one through the minimum number of buttons."""
    if n <= 2:
        return [2**n]
    bits = [2, n-2, n-2, *range(n-3, 0, -1)]
    size = 1
    result = []
    for k in sorted(bits, reverse=True):
        size <<= k
        result.append(size)
    return result


def add_button(group, turn, n):
    """Enumerate cosets by pressing a new button until its power is back in group."""
    result = dict(group)
    step = turn
    while view(step, n) not in group:
        for p in group.values():
            q, _ = compose(p, step, n)
            key = view(q, n)
            assert key not in result
            result[key] = q
        step, _ = compose(step, turn, n)
    return result


def walk(n, limit=None):
    """Check both panels at depth n, optionally stopping at a given button count."""
    buttons = list(panel(n))
    # The next pair in the infinite list is invisible at this depth.
    mixed = [turn_left(p, n) for p in buttons[1:]] + buttons[:1]
    sizes = []
    for turns in (buttons, mixed):
        group = {view(HOME, n): HOME}
        row = []
        for turn in turns[:limit]:
            group = add_button(group, turn, n)
            row.append(len(group))
        if len(row) == len(turns):
            assert len(group) == counts(2, n)[2]
        sizes.append(row)
    assert sizes[1] == capacities(n)[:limit]
    print(f'Depth {n}   direct {sizes[0]}   mixed {sizes[1]}')


def all_dots(n):
    """Enumerate genuine dots by the free-coordinate rule, independently of turns."""
    dots = []
    for words in product(*(even_words(j+1) for j in range(2, n))):
        p = point(words, n)
        for _ in range(4):
            dots.append(p)
            p = turn_left(p, n)
    assert len({view(p, n) for p in dots}) == len(dots) == counts(2, n)[2]
    return dots


def extend(group, button, table):
    """Adjoin one arbitrary turn to an enumerated subgroup of dot indices."""
    if button in group:
        return group
    larger = set(group)
    step = button
    while step not in group:
        larger.update(table[step][i] for i in group)
        step = table[step][button]
    return frozenset(larger)


def exhaustive(n):
    """Test every button choice through n-1 buttons. Merge identical reachable sets."""
    dots = all_dots(n)
    index = {view(p, n): i for i, p in enumerate(dots)}
    table = [[index[view(compose(p, q, n)[0], n)] for q in dots] for p in dots]
    old = [view(p, n-1) for p in dots]
    assert dots[0] == HOME
    groups = {frozenset({0})}
    for k in range(1, n):
        groups = {extend(g, b, table) for g in groups for b in index.values()}
        best = max(map(len, groups))
        assert best == capacities(n)[k-1]
        print(f'{n} layers, up to {k} buttons   {len(groups)} reachable sets   maximum {best}')
    if n == 4:
        full = [g for g in groups if len({old[i] for i in g}) == counts(2, n-1)[2]]
        assert full and all(len(g) == 64 for g in full)
        returns = {frozenset(diagonal(dots[i][1], 3) for i in g if old[i] == old[0])
                   for g in full}
        assert returns == {frozenset(('0000', '1010', '0101', '1111'))}
        print(f'All {len(full)} sets covering the old view give', *sorted(returns.pop()))


def native_square(grid, executable):
    """Use the existing C++ squared-radius probe with zero second coordinate."""
    cells = [pos for pos, c in grid.items() for _ in range(c)]
    data = [str(len(cells)), *(f'{x} {y}' for x, y in cells), '0']
    run = subprocess.run([executable], input=' '.join(data)+'\n', text=True,
                         capture_output=True, check=True, timeout=5, cwd=executable.parent)
    result = {}
    for line in run.stdout.splitlines():
        x, y, c = map(int, line.split())
        result[x, y] = c
    return result


def check_returns(executable):
    """Double every possible first B layer and compare both stripe parities."""
    checked = native = 0
    for j in range(3, 9):
        reached = set()
        for word in even_words(j):
            p = point(['0'*(r+1) for r in range(2, j-1)] + [word], j+1)
            (x, y), (tx, ty) = compose(p, p, j+1)
            assert all(sum(pos) > j for tail in (tx, ty) for pos in tail)
            assert view((x, y), j) == view(HOME, j)
            reached.add(diagonal(y, j))
            if executable and j <= 5:
                a, b = p
                aa, bb, total = [native_square(g, executable) for g in (a, b, add(a, b))]
                # Compare the complete finite products after eliminating X, including overflow.
                assert chart(add(aa, bb, -1), 2) == chart(add(x, tx), 2)
                assert chart(add(total, add(aa, bb), -1), 2) == chart(add(y, ty), 2)
                native += 1
            checked += 1
        expected = {w for w in even_words(j+1) if w[::2].count('1') % 2 == 0}
        assert reached == expected and len(reached) == 2**(j-1)
    print(f'{checked} return patterns tested for new layers 3 through 8.')
    if executable:
        print(f'{native} doubled pairs agree with C++ including both complete finite tails.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    for depth in range(1, 6):
        walk(depth)
    walk(6, limit=3)
    for depth in (3, 4):
        exhaustive(depth)
    check_returns(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None)
