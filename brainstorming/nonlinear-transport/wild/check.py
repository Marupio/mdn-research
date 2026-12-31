"""Conservative pair routing vs direct enumeration of increasing chains."""
from itertools import combinations, product
from subprocess import check_output
import sys


def route(board, labelled=False):
    """Read rows bottom first. Return east (bottom up) and north (left to right)."""
    north = [0] * len(board[0])
    east = []
    for j, row in enumerate(board, 1):
        x = j if labelled else 1
        for i, m in enumerate(row):
            y = north[i]
            if m:
                x, north[i] = y, x
            elif labelled:
                x, north[i] = max(x, y), min(x, y)
            else:
                x, north[i] = x | y, x & y
        east.append(x)
    assert sorted(t for t in east + north if t) == (
        list(range(1, len(board) + 1)) if labelled else [1] * len(board))
    return east, north


def chain_masks(h, w):
    """Enumerate every possible chain by choosing its rows and columns."""
    for length in range(1, min(h, w) + 1):
        for rows in combinations(range(h), length):
            for cols in combinations(range(w), length):
                mask = sum(1 << (j*w + i) for j, i in zip(rows, cols))
                yield mask, rows[0], cols[-1], length


def exhaust(h, w):
    """Test all suffix/prefix queries by scanning chains present in the grid."""
    chains = list(chain_masks(h, w))
    for code in range(1 << (h*w)):
        board = [[(code >> (j*w + i)) & 1 for i in range(w)] for j in range(h)]
        east, north = route(board)
        e, n = route(board, True)
        assert [int(t > 0) for t in e + n] == east + north
        best = [[0] * (w+1) for _ in range(h+1)]
        for mask, first, last, length in chains:
            if code & mask == mask:
                for k, c in product(range(first+1), range(last+1, w+1)):
                    best[k][c] = length  # lengths visited in increasing order
        for k in range(h+1):
            for c in range(w+1):
                assert sum(t > k for t in n[:c]) == best[k][c]
    print(h, 'by', w, 'passed', 1 << (h*w), 'boards')


def ordinary(board, native):
    """Keep ordinary digits and raw edge counts. Optionally check full C++ grid."""
    h, w = len(board), len(board[0])
    north, east, inside = [0]*w, [], {}
    for j, row in enumerate(board):
        x = 2
        for i, m in enumerate(row):
            x, r = divmod(m + x + north[i], 2)
            north[i] = x
            if r:
                inside[i, j] = r
        east.append(x)
    if native:
        def settle(pile):
            data = ''.join(f'{i} {j} {n}\n' for (i,j), n in pile.items())
            reply = check_output([native], input=data, text=True)
            return {(int(i),int(j)): int(n) for i,j,n in map(str.split,reply.splitlines())}
        raw = {(i,j): m+2*(i==0) for j,row in enumerate(board) for i,m in enumerate(row)}
        residual = {(w,j): n for j,n in enumerate(east)}
        residual.update({(i,h): n for i,n in enumerate(north)})
        assert settle(raw) == settle({**inside, **residual})
    return east, north


if __name__ == '__main__':
    native = sys.argv[1] if len(sys.argv) > 1 else None
    for board, expected in [(((0,0,0),(0,1,1)), [0,1,0]),
                            (((0,1,0),(0,0,1)), [0,1,1])]:
        assert ordinary(board, native) == ([0,1], [1,1,1])
        assert route(board)[1] == expected
        print(board, 'north labels', route(board, True)[1])
    print('Ordinary native residual checks:', bool(native))
    for shape in ((2,3), (3,4), (4,3)):
        exhaust(*shape)
