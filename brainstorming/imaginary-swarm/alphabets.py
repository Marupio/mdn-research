"""Construct finite complex displays and compare both whole polynomial rows."""
from collections import defaultdict
from itertools import combinations, product
from random import Random
from check import chart


def residue(v, b):
    """Balanced residue, choosing the negative representative at an even tie."""
    return (v+b//2) % b - b//2


def settle(raw, base, pair):
    """Return the signed output, failing the test if it exceeds 256 layers."""
    work = defaultdict(lambda: [0, 0])
    for site, v in raw.items():
        work[site] = list(v)
    result = {}
    for n in range(256):
        if not work:
            return result
        for x in range(n+1):
            y = n-x
            v = work.pop((x, y), None)
            if v is None:
                continue
            if base > 2:
                digit = tuple(residue(a, base) for a in v)
            elif all(a % 2 for a in v):
                priority = int(pair[0][0] == pair[1][0])
                digit = next(w for w in pair if w[priority]*v[priority] > 0)
            else:
                digit = tuple((1 if a > 0 else -1)*(a % 2) for a in v)
            if any(digit):
                result[x, y] = digit
            for k in range(2):
                q, r = divmod(v[k]-digit[k], base)
                assert r == 0
                if q:
                    work[x+1, y][k] += q
                    work[x, y+1][k] += q
    raise AssertionError("test cutoff reached with carries pending")


def verify():
    examples = [{(0, 0): v} for v in product(range(-5, 6), repeat=2)]
    rng = Random(20261221)
    for _ in range(40):
        examples.append({p: (rng.randint(-8, 8), rng.randint(-8, 8))
                         for p in product(range(3), repeat=2)})
    choices = [(2, pair) for pair in combinations(product((-1, 1), repeat=2), 2)]
    choices.extend((b, None) for b in (3, 4, 5, 10))
    for b, pair in choices:
        for raw in examples:
            answer = settle(raw, b, pair)
            for k in range(2):
                assert chart({p:v[k] for p,v in raw.items()}, b) == chart(
                    {p:v[k] for p,v in answer.items()}, b)
            if pair:
                assert all(0 in v or v in pair for v in answer.values())
            else:
                assert all(-(b//2) <= a <= (b-1)//2 for v in answer.values() for a in v)
    print(len(choices)*len(examples), "complete complex displays, both rows verified")


if __name__ == '__main__':
    verify()
