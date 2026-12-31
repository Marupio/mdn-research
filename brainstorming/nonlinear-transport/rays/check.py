"""Exact delivery-order, closure, scattering and reserve tests."""
from collections import Counter, defaultdict
from itertools import product
from random import Random


def close(a, b, cap):
    """Compute outgoing counts directly from total inputs."""
    left = (a + b) % 2
    x, y = min(a, cap), min(b, cap)
    if not b:
        return a - left, 0
    if not a:
        return 0, b - left
    if x == y and not left:
        return a, b
    if x > y or (x == y and a % 2):
        return a + 1 - left, b - 1
    return a - 1, b + 1 - left


def run(depth, sources, rng, cap=float("inf")):
    """Deliver individual units in random order, draining before each closure."""
    waiting = list(sources)
    totals = defaultdict(lambda: [0, 0])
    streams = Counter()
    digits = set()
    exits = Counter()

    def send(i, j, d):
        streams[i, j, d] += 1
        if i+j == depth:
            exits[i, j, d] += 1
        else:
            waiting.append((i+int(d == 0), j+d, d))

    for n in range(depth+1):
        for i in range(n+1):
            j = n-i
            while waiting:
                u, v, d = waiting.pop(rng.randrange(len(waiting)))
                counts = totals[u, v]
                if counts[d]:
                    send(u, v, d)
                counts[d] += 1
            a, b = totals[i, j]
            live = [max(a-1, 0), max(b-1, 0)]
            assert [streams[i, j, d] for d in (0, 1)] == live
            odd = (a+b) % 2
            if odd:
                digits.add((i, j))
            x, y = min(a, cap), min(b, cap)
            if x == y and not odd:
                if x:
                    send(i, j, 0)
                    send(i, j, 1)
            else:
                winner = int(x < y or (x == y and b % 2))
                for _ in range(int(a > 0)+int(b > 0)-odd):
                    send(i, j, winner)
            assert (streams[i, j, 0], streams[i, j, 1]) == close(a, b, cap)
    assert len(sources) == len(digits)+sum(exits.values())
    return digits, exits, streams


def train(xs, ys, gap, rng, cap=float("inf")):
    """Predict all retained digits and labelled cutoff edges without simulation."""
    depth = gap * (len(xs)+len(ys)) + 2
    seeds = []
    expected = set()
    out = Counter()
    for k, a in enumerate(xs, 1):
        j = gap*k
        seeds += [(0, j, 0)] * a
        out[depth-j, j, 0] = a
    for h, b in enumerate(ys, 1):
        i = gap*h
        seeds += [(i, 0, 1)] * b
        for k in range(1, 1+min(len(xs), b//2)):
            j = gap*k
            expected.update([(i+1, j), (i, j+1)])
        if b > 2*len(xs):
            out[i, depth-i, 1] = b-2*len(xs)
    return run(depth, seeds, rng, cap)[:2] == (expected, out)


def main():
    rng = Random(413)
    hand = [(0, 2, 0)]*6 + [(2, 0, 1)]*4
    digits, exits, edges = run(6, hand, rng)
    assert digits == {(3, 2), (2, 3)}
    assert exits == {(4, 2, 0): 6, (2, 4, 1): 2}
    assert (edges[2, 2, 0], edges[2, 2, 1]) == (7, 3)
    print("6 vs 4", sorted(digits), sorted(exits.items()))
    for a, b in product(range(32), repeat=2):
        for d, n in enumerate((a, b)):
            future = (a, a+b+2) if d == 0 else (a+b+2, b)
            assert close(*future, 100)[d] == max(n-1, 0)
    for _ in range(100):
        seeds = [(rng.randrange(3), rng.randrange(3), rng.randrange(2))
                 for _ in range(32)]
        for cap in (5, 100):
            assert run(7, seeds, rng, cap) == run(7, seeds, rng, cap)
    print("1024 storage witnesses, 200 pairs of random schedules")
    for _ in range(120):
        xs = rng.choices(range(10, 17, 2), k=rng.randrange(1, 6))
        ys = rng.choices(range(2, 9, 2), k=rng.randrange(1, 6))
        gap = rng.randrange(2, 5)
        assert train(xs, ys, gap, rng)
        assert train(xs, ys, gap, rng, 9)
    print("120 trains twice, exact and capped counts")
    assert not train([6, 6], [4], 1, rng)
    adjacent = [(0, 1, 0)]*6 + [(0, 2, 0)]*6 + [(1, 0, 1)]*4
    digits, exits, edges = run(5, adjacent, rng)
    assert (edges[1, 2, 0], edges[1, 2, 1]) == (6, 2)
    assert digits == {(2, 1), (1, 2)}
    assert exits[1, 4, 1] == 2
    print("Adjacent rows break the prediction, with two Y survivors")


if __name__ == "__main__":
    main()
