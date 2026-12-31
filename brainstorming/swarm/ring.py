"""First returns of a single right-moving pulse. Run with Python 3 from any directory."""

from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "research"))
from forward_completion.windows import add, multiply, sweep

ONE = {(0, 0): 1}
X = {(1, 0): 1}
Y = {(0, 1): 1}


def tick(state, depth):
    """Collide then stream on a ring. Return the visible state and local overflow."""
    m = len(state)
    result = [[None, None] for _ in state]
    tails = []
    for j, (right, left) in enumerate(state):
        flux = add(multiply(X, right), multiply(Y, left), -1)
        result[(j+1) % m][0], tr = sweep(add(right, flux, -1), 2, 2, depth)
        result[(j-1) % m][1], tl = sweep(add(left, flux), 2, 2, depth)
        tails.append((tr, tl))
    return result, tails


def direct(m, n):
    """Find the first return at every depth through n by visiting every tick."""
    start = [[ONE, {}]] + [[{}, {}] for _ in range(m-1)]
    state = start
    returns = []
    for t in range(1, m * 2**n + 1):
        state, tails = tick(state, n)
        total = {}
        for pair, boundary in zip(state, tails):
            for grid, tail in zip(pair, boundary):
                assert all(sum(pos) == n for pos in tail)
                total = add(total, grid)
        assert sweep(total, 2, 2, n)[0] == ONE
        if t % m:
            assert (0, 0) in state[t % m][0]
            continue
        missed = min((sum(p) for pair, original in zip(state, start)
                      for g, g0 in zip(pair, original) for p in g.keys() ^ g0.keys()),
                     default=n)
        returns.extend([t] * (missed - len(returns)))
        if len(returns) == n:
            return returns
    raise AssertionError((m, returns))


def independent(m, n):
    """Use integer coefficients in X with Y eliminated via Y=2-X. No grid routines."""
    zero = (0,) * n
    r = [(1,) + zero[1:]] + [zero] * (m-1)
    l = [zero] * m
    initial = r + l
    for t in range(1, m * 2**n + 1):
        nr, nl = [], []
        for a, b in zip(r, l):
            # Outgoing left = X(R+L)-L. Obtain outgoing right by conservation.
            c = tuple(((a[i-1]+b[i-1] if i else 0)-b[i]) % (1 << (n-i))
                      for i in range(n))
            nl.append(c)
            nr.append(tuple((a[i]+b[i]-c[i]) % (1 << (n-i)) for i in range(n)))
        r, l = nr[-1:] + nr[:-1], nl[1:] + nl[:1]
        if r + l == initial:
            return t
    raise AssertionError((m, n))


def prediction(m, n):
    """Predicted first positive tick restoring the whole visible pulse."""
    if m == 1:
        return 1 if n == 1 else 2
    if m == 2:
        return m
    return m << max(0, n - (1 if m % 2 else 2))


def check_lap(m, probe):
    """Compare all layer-two discrepancies after the first even lap multiple."""
    depth = 3
    state = [[ONE, {}]] + [[{}, {}] for _ in range(m-1)]
    h = m if m % 2 else m//2
    rows = []
    for _ in range(2*h):
        old = state
        state, _ = tick(old, depth)
        if probe:
            for j, (r, l) in enumerate(old):
                fields = [str(depth)]
                for grid in (r, l, state[(j+1) % m][0], state[(j-1) % m][1]):
                    fields.append(str(len(grid)))
                    fields.extend(f"{x} {y}" for x, y in grid)
                rows.append(" ".join(fields))
    if probe:
        result = subprocess.run([probe], input="\n".join(rows)+"\n", text=True,
                                capture_output=True, check=True)
        assert int(result.stdout) == len(rows)
    expected = [[ONE, {}]] + [[{}, {}] for _ in range(m-1)]
    for j in range(h):
        if h % 2 and j:
            expected[-2*j % m][0] = {(1, 1): 1}
        if h % 2 == 0:
            expected[-2*j % m][1] = {(1, 1): 1, (2, 0): 1}
    assert state == expected
    return len(rows)


if __name__ == "__main__":
    for size in range(1, 13):
        times = direct(size, 6)
        assert times == [independent(size, n) for n in range(1, 7)]
        assert times == [prediction(size, n) for n in range(1, 7)]
        print(size, *times)

    native = sys.argv[1] if len(sys.argv) > 1 else None
    count = sum(check_lap(m, native) for m in range(3, 17))
    print("Layer-two profiles matched for 3–16 sites")
    if native:
        print("Native collisions checked", count)
