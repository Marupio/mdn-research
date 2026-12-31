"""Short independent checks of clocks and of the congruence calculation."""
from itertools import product
from random import Random
from echo_chart import digits, measured
from chain import classify, obstruction, order2, generator, sweep, multiply
from local import feasible, feasible_columns


def timing():
    """Compare diagonal information against the clock law, including off-ticks."""
    for length, gap in [(1, 1), (2, -3), (3, 4), (4, 6), (5, 8), (6, -16), (7, 8)]:
        period = 1 << (2*length-1).bit_length()
        m = order2(gap)
        depth = m+2*length
        spots = [(j+1+m)*depth+j for j in range(length)]
        passes = []
        for t in range(2*period):
            keys = set()
            for signs in product("+-", repeat=length):
                if not t:
                    keys.add("0"*length)
                else:
                    coeff = [c*gap//8 for c in measured(signs, t)]
                    bits = digits(coeff, depth)
                    keys.add("".join(bits[i] for i in spots))
            if len(keys) == 2**length:
                passes.append(t)
        assert passes == [period-1, 2*period-1]
        print(length, "switches, successful ticks in two periods", passes)


def beyond_examples():
    """Probe the general bounds with uneven lengths and non-power-of-two gaps."""
    rng = Random(20261218)
    results = {"finite": 0, "infinite": 0, "impossible": 0}
    for _ in range(120):
        n = rng.randrange(2, 30)
        w = "".join(rng.choices("+-", k=n-1))
        m = rng.randrange(8)
        gap = rng.choice([-7, -3, 3, 5, 11]) << m
        bound = m+1+(m-1)**2//4
        kind = classify(w, gap)[0]
        j, tails = obstruction(w, gap, bound)
        results[kind] += 1
        assert (kind == "impossible") == (j is not None)
        if j is None:
            assert feasible(w, gap, bound+1)
        else:
            assert feasible(w, gap, j+1) and not feasible(w, gap, j+2)
    print("120 additional fixed-seed tests", results)


def grid_endpoints():
    """Compare full sets of admissible gap windows by two independent methods."""
    depth = 4
    columns = [{j: v for j, v in enumerate(c)}
               for c in product(*(range(1 << (depth-j)) for j in range(depth)))]
    pos = [(i, k-i) for k in range(depth) for i in range(k+1)]
    count = 0
    for length in range(1, 5):
        for w in product("+-", repeat=length):
            d = classify(w, 1)[1]
            n = max(0, depth-d)
            size = n*(n+1)//2
            expected = set()
            for i in range(1 << size):
                q = {p: 1 for j, p in enumerate(pos[:size]) if i >> j & 1}
                digits, tail = sweep(multiply(q, generator(w)), 2, 2, depth)
                expected.add(frozenset(digits))
            assert len(expected) == 2**size
            for c in columns:
                grid = {(0, j): v for j, v in c.items()}
                digits, tail = sweep(grid, 2, 2, depth)
                assert feasible_columns(w, c, depth+1) == (frozenset(digits) in expected)
                count += 1
    print(count, "grid boundary comparisons at depth 4")


if __name__ == "__main__":
    timing()
    beyond_examples()
    grid_endpoints()
