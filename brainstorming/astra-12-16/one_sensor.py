"""Find the earliest one-site recovery for tiny cones and verify a sufficient bound."""
from math import comb
from snapshot import paths, split
from test_walk import histories


def weights(k, T, site):
    """Integer weights of every binary injection in one sensor at step T."""
    return [2**t*paths(T-t, site-j) for t in range(k) for j in range(t+1)]


def distinct_sums(values):
    """Inductively test whether every subset sum is distinct."""
    sums = {0}
    for v in sorted(values):
        extra = {u+v for u in sums}
        if extra & sums:
            return False
        sums.update(extra)
    return True


def earliest(k, limit):
    """Search all sites up to and including the stated time limit."""
    for T in range(k-1, limit+1):
        for i in range(T+1):
            if distinct_sums(weights(k, T, i)):
                return T, i
    raise ValueError("No observation in the bounded search")


def unpack(v, k, D):
    """Recover the k terminal integers from the one far-edge reading."""
    result = []
    for power in reversed(range(k)):
        d, v = divmod(v, comb(D, power))
        result.append(d)
    return result


if __name__ == "__main__":
    for k, expected in [(2, (3, 1)), (3, (7, 2)), (4, (15, 4)), (5, (27, 4))]:
        T, i = earliest(k, 27)
        assert (T, i) == expected
        totals = [0]
        for w in weights(k, T, i):
            totals.extend([v+w for v in totals])
        totals.sort()
        gap = min(y-x for x, y in zip(totals, totals[1:]))
        assert gap == {2: 1, 3: 1, 4: 2, 5: 2}[k]
        if k == 4:
            assert 4488 in totals and 4490 in totals
        M = k*2**(k-1)
        D = (M+2)*(k-1)
        w = weights(k, D+k-1, k-1)
        assert distinct_sums(w)
        if k <= 4:
            values = set()
            for h in histories(k):
                values.add(split(h, T+1)[i])
                v = sum(x*y for x, y in zip(w, [x for row in h for x in row]))
                assert unpack(v, k, D) == split(h, k)
            assert len(values) == 2**(k*(k+1)//2)
        print("layers", k, "earliest step", T, "site", i, "sufficient step", D+k-1, "minimum numerator gap", gap)
