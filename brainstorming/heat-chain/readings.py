"""Compare the single grid with signed one-direction readings of the same evolution."""

from itertools import product
from math import inf


def trace(w, gap, a, ticks):
    """Read every update in ordinary one-direction binary arithmetic, prior to truncation."""
    x, y = 2*a, 2*(1-a)
    u = [0]*(len(w)+1)+[gap]
    out = [0]
    for _ in range(ticks):
        v = [0]
        for i, sign in enumerate(w, 1):
            p, q = (x, y) if sign == "+" else (y, x)
            v.append(p*u[i-1]+q*u[i+1]-u[i])
        u = v+[gap]
        out.append(u[-2])
    return out


def valuation(x):
    """First occupied ordinary binary position, counting from zero."""
    return (x & -x).bit_length()-1 if x else inf


def verify():
    """Directly compare the signed readings for the seven-switch example."""
    words = list(map("".join, product("+-", repeat=7)))
    settings = range(-12, 13)
    traces = {w: [trace(w, 8, a, 31) for a in settings] for w in words}
    from echo import cold, next_state
    for w in words:
        u = cold(w, 8)
        for t in range(32):
            for a, row in zip(settings, traces[w]):
                observed = sum(v*(2*a)**x*(2-2*a)**y for (x, y), v in u[-2].items())
                assert observed == row[t]
            u = next_state(w, u)
    print("102,400 scalar samples matched readings of finite grids")
    seen = []
    for depth in range(1, 24):
        full = {tuple(z % (1 << depth) for row in traces[w] for z in row) for w in words}
        single = {traces[w][settings.index(2)][15] % (1 << depth) for w in words}
        expected = 2**max(0, min(7, 1+(depth-5)//3))
        assert len(full) == len(single) == expected
        if depth in (5, 8, 11, 14, 17, 20, 23):
            seen.append((depth, len(full)))
    pairs = 0
    for i, w in enumerate(words):
        for v in words[:i]:
            h = next(j for j in range(7) if w[-1-j] != v[-1-j])
            for a, left, right in zip(settings, traces[w], traces[v]):
                bound = 4 if not h else 4+h*valuation(4*a*(1-a))
                assert valuation(left[15]-right[15]) == bound
                assert all(valuation(x-y) >= bound for x, y in zip(left, right))
                pairs += 1
    print(pairs, "word-pair/setting tests at ticks 0 through 31")
    print("depth and distinct one-direction results", seen)
    for a in settings:
        assert (trace("++", 1, a, 3)[3]-trace("-+", 1, a, 3)[3]) % 16 == 0
    print("Two-switch example indistinguishable modulo 16 at all 25 tested settings")


if __name__ == "__main__":
    verify()
