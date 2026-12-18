"""Exact decimal centre factors and period sets for positive matched term counts."""

from collections import deque
from functools import lru_cache

WEIGHTS = {3: (1, 3, 0, 4, 1), 4: (1, 4, 2, 3, 1)}
DELTA = {3: (0, 0, 3, 0, 1), 4: (0, 0, 0, 0, 3)}


def weight(j, m):
    """Digit product of the high part m, reducing after each multiplication."""
    w = 1
    while m:
        m, digit = divmod(m, 5)
        w = w * WEIGHTS[j][digit] % 5
    return w


def from_weight(d, n, w):
    """Combine one low digit and the supplied high weight into a decimal letter."""
    a, j = divmod(d, 5)
    r = n % 5
    if j < 3:
        b = 1 if j < 2 else r
    else:
        b = r**(j-1) + w * DELTA[j][r]
    z = pow(r, a, 5)*b % 5
    return z + 5*((n-z) % 2)


def centre(d, n):
    """Centre digit, one finite n-term factor on each of d axes."""
    assert d >= 2 and n >= 1
    j = d % 5
    w = weight(j, n//5) if j >= 3 else 1
    return from_weight(d, n, w)


def shifts(w):
    """Direct definition on a finite slice, deliberately independent of KMP."""
    return tuple(p for p in range(1, len(w)) if w[p:] == w[:-p])


def borders(w):
    """All positive proper border lengths, largest first, by prefix function."""
    failure = [0]*len(w)
    for i in range(1, len(w)):
        b = failure[i-1]
        while b and w[i] != w[b]:
            b = failure[b-1]
        failure[i] = b + (w[i] == w[b])
    out = []
    b = failure[-1]
    while b:
        out.append(b)
        b = failure[b-1]
    return tuple(out)


@lru_cache(None)
def adjacent(j):
    """All reachable pairs (w(m),w(m+1)), each with one positive witness m."""
    row = WEIGHTS[j]
    # m=0 is allowed for building states, but not as a window start.
    todo = deque([0])
    seen = set()
    witnesses = {}
    while todo:
        m = todo.popleft()
        state = (weight(j, m), weight(j, m+1))
        if m > 0:
            witnesses.setdefault(state, m)
        if state not in seen:
            seen.add(state)
            todo.extend(5*m+r for r in range(5))
    assert set(witnesses) == seen
    return witnesses


def blocks(d, n):
    """Produce (one start, slice covering n offsets) from each pair of high states."""
    j = d % 5
    if j < 3:
        yield 1, 10, bytes(centre(d, t) for t in range(1, n+10))
        return
    size = 5
    while size < n:
        size *= 5
    low = [weight(j, t//5) for t in range(size)]
    for (left, right), m in adjacent(j).items():
        # Flip all parities together if necessary. Equality is unaffected.
        word = bytes(from_weight(d, t, high*low[t % size] % 5)
                     for t, high in enumerate([left]*size + [right]*size))
        yield size*m, size, word


def period_sets(d, n):
    """Return every distinct shift tuple at length n and a positive start for it."""
    assert d >= 2 and n >= 1
    result = {}
    for start, size, word in blocks(d, n):
        for i in range(size):
            key = tuple(n-b for b in borders(word[i:i+n]))
            result.setdefault(key, start+i)
    return result


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dimension', type=int)
    parser.add_argument('length', type=int)
    parser.add_argument('--show', action='store_true', help='list each set and one starting term count')
    args = parser.parse_args()
    result = period_sets(args.dimension, args.length)
    print('distinct period sets:', len(result))
    if args.show:
        for key, start in sorted(result.items()):
            print(start, key)
