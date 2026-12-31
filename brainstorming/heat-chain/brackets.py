"""Two exhaustive enumerations. No Gray path libraries needed."""

from collections import Counter
from itertools import product, permutations, combinations
from math import comb
from chain import heights, generator, polynomial


def balanced(r):
    """All switch words on 2^r links with span r whose D is exactly 2^r."""
    accepted = set()
    for signs in product("+-", repeat=2**r-1):
        h = tuple(heights(signs))
        if max(h) == r and polynomial(generator(signs)) == {0: 2**r}:
            accepted.add(h)
    return accepted


def cube(r):
    """Count ordered paths through all bit strings by the weight sequence seen."""
    tally = Counter()
    weights = []
    def extend(vertex, visited):
        weights.append(vertex.bit_count())
        if len(weights) == 2**r:
            tally[tuple(weights)] += 1
        else:
            for bit in range(r):
                candidate = vertex ^ (1 << bit)
                if not visited >> candidate & 1:
                    extend(candidate, visited | (1 << candidate))
        weights.pop()
    for v in range(2**r):
        extend(v, 1 << v)
    return tally


def lift(path, r):
    """Independently search prescribed ranks by adding or removing a set member."""
    alphabet = frozenset(range(r))
    def extend(prefix):
        if len(prefix) == len(path):
            return prefix
        old = prefix[-1]
        options = old if len(old) > path[len(prefix)] else alphabet-old
        for element in options:
            new = old ^ {element}
            if new not in prefix:
                solution = extend(prefix+[new])
                if solution:
                    return solution
        return None
    # Permuting the labels sends any initial set of this size to this one.
    return extend([frozenset(range(path[0]))])


def independent(r):
    """Generate by spending Pascal counts, bypassing polynomial and switch tests."""
    remaining = [comb(r, i) for i in range(r+1)]
    def visit(prefix):
        if len(prefix) == 2**r:
            yield tuple(prefix)
            return
        options = (prefix[-1]-1, prefix[-1]+1) if prefix else range(r+1)
        for j in options:
            if 0 <= j <= r and remaining[j]:
                remaining[j] -= 1
                yield from visit(prefix+[j])
                remaining[j] += 1
    yield from visit([])


def exceptions():
    """Reverse, complement and move an endpoint empty set to the other end."""
    basic = tuple(map(int, "0121212323234321"))
    result = set()
    for h in (basic, basic[1:]+basic[:1]):
        for v in (h, h[::-1]):
            result.add(v)
            result.add(tuple(4-i for i in v))
    return result


def pairs():
    """List the possible orders of the four remaining pairs in the hand proof."""
    free = ["".join(c) for c in combinations("abcd", 2) if c not in (("a","b"), ("b","c"))]
    for p, q, r, s in permutations(free):
        if "c" not in p or "d" not in s:
            continue
        a, b = set(p+q), set(q+r)
        if len(a) == len(b) == 3 and a != b:
            yield p, q, r, s


if __name__ == "__main__":
    for r in range(1, 5):
        walks, tally = balanced(r), cube(r)
        assert set(tally) <= walks
        ranks = set(independent(r))
        assert ranks == walks
        assert {h for h in ranks if lift(h, r)} == set(tally)
        assert walks-set(tally) == (exceptions() if r == 4 else set())
        print("brackets", r, "walks", len(walks), "liftable", len(tally),
              "ordered cube paths", sum(tally.values()))
    print("pair orders", list(pairs()))
    for path in sorted(exceptions()):
        print("cannot lift", "".join(map(str, path)))
