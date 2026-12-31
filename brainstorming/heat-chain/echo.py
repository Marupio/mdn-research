"""Cold start with fixed endpoints. One sample at the rightmost interior site."""
from itertools import combinations, product
from chain import X, Y, EXAMPLES, add, multiply, order2, polynomial, sweep


def next_state(word, state):
    """Add the directed imbalance everywhere simultaneously, retaining signed counts."""
    result = [state[0]]
    for i, s in enumerate(word, 1):
        a, b = (X, Y) if s == "+" else (Y, X)
        neighbours = add(multiply(a, state[i-1]), multiply(b, state[i+1]))
        result.append(add(neighbours, state[i], -1))
    return result+[state[-1]]


def cold(word, gap):
    """Hold endpoints at 0 and gap and start all interior sites at zero."""
    return [{} for _ in range(len(word)+1)]+[{(0, 0): gap}]


def observe(grid, depth):
    """Return visible support and the complete overflow with an exact identity check."""
    bits, tail = sweep(grid, 2, 2, depth)
    assert polynomial(add(bits, tail)) == polynomial(grid)
    return frozenset(bits), tail


def snapshot(word, gap, tick):
    """Compute the full signed rightmost interior grid at a given tick."""
    state = cold(word, gap)
    for _ in range(tick):
        state = next_state(word, state)
    return state[-2]


def read(bits, length, m):
    """Measure exactly one fixed digit per switch, starting on the Y edge."""
    return "".join("1" if (h, h+m+1) in bits else "0" for h in range(length))


def decode(digits, gap, tick):
    """Recover signs from right to left at a suitable all-ones binary time."""
    m = order2(gap)
    if tick & (tick+1) or tick < 2*len(digits)-1:
        raise ValueError("expected 2^k - 1 >= twice the switch count minus one")
    suffix = ""
    for h, bit in enumerate(digits):
        trial = "+"*(len(digits)-h)+suffix
        bits, tail = observe(snapshot(trial, gap, tick), m+2*h+2)
        suffix = ("+" if ((h, h+m+1) in bits) == (bit == "1") else "-")+suffix
    return suffix


def census(length, gap):
    """Check the fixed cells, all pairs of leading patterns and the cold return."""
    m = order2(gap)
    tick = (1 << (2*length-1).bit_length())-1
    depth = m+2*length
    views, values = {}, {}
    for word in map("".join, product("+-", repeat=length)):
        state = cold(word, gap)
        for _ in range(tick):
            state = next_state(word, state)
        bits, tail = observe(state[-2], depth)
        views[word] = bits
        values[word] = read(bits, length, m)
        assert decode(values[word], gap, tick) == word
        if length >= 2:
            state = next_state(word, state)
            order = m+1+order2(tick+1)
            visible = [bool(observe(g, order+1)[0]) for g in state[1:-1]]
            assert visible == [False]*(length-2)+[True, False]
            assert not any(observe(g, order)[0] for g in state[1:-1])
    assert len(set(values.values())) == 2**length
    for a, b in combinations(views, 2):
        h = next(i for i in range(length) if a[-i-1] != b[-i-1])
        diff = views[a] ^ views[b]
        layer = m+1+2*h
        leading = {(h+j, h+m+1-j) for j in range(m+2) if j & (m+1) == j}
        assert {p for p in diff if sum(p) <= layer} == leading
    print(length, "switches, gap", gap, "tick", tick, len(views), "distinct readings")
    if length == 7:
        print({w: values[w] for w in EXAMPLES})


def times():
    """Compare timing choices for the seven-switch experiment."""
    words = list(map("".join, product("+-", repeat=7)))
    for t in (12, 13, 14, 15, 16):
        bits = [observe(snapshot(w, 8, t), 20)[0] for w in words]
        print("tick", t, "fixed diagonal", len({read(b, 7, 3) for b in bits}),
              "whole depths 16,17,20", [len({frozenset(p for p in b if sum(p)<n)
                                               for b in bits}) for n in (16,17,20)])


if __name__ == "__main__":
    for length, gap in [(1, 1), (2, 2), (3, -12), (4, 5), (5, 32), (6, 6), (7, 8)]:
        census(length, gap)
    times()
