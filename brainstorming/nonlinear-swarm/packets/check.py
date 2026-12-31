"""Compare individual deliveries with an independent closed formula on a triangle."""

from itertools import product
from random import Random


def target(site, direction):
    i, j = site
    return (i + 1, j) if direction == 0 else (i, j + 1)


def formula(a, b, closed):
    x, y = a // 2, b // 2
    scatter = int(closed and a % 2 and b % 2)
    output = (2*x - x//2 + y//2 + scatter, 2*y - y//2 + x//2 + scatter)
    state = (a%2 - scatter, b%2 - scatter, x%2, y%2)
    return state, output


def receive(state, direction):
    state[direction] ^= 1
    if state[direction]:
        return ()
    state[2 + direction] ^= 1
    if state[2 + direction]:
        return (direction, direction)
    return (0, 1)


def bulk(sites, sources, closed):
    totals = {p: [0, 0] for p in sites}
    state, edges = {}, {}
    for p, direction in sources:
        totals[p][direction] += 1
    for p in sites:
        state[p], edges[p] = formula(*totals[p], closed)
        for d, amount in enumerate(edges[p]):
            q = target(p, d)
            if q in totals:
                totals[q][d] += amount
    return state, edges


def events(sites, sources, rng):
    memory = {p: [0]*4 for p in sites}
    counts = {p: [0, 0] for p in sites}

    def send(p, directions):
        for d in directions:
            counts[p][d] += 1
            q = target(p, d)
            if q in memory:
                pending.append((q, d))

    def drain():
        while pending:
            p, d = pending.pop(rng.randrange(len(pending)))
            send(p, receive(memory[p], d))

    def verify(inputs, closed):
        state, edges = bulk(sites, inputs, closed)
        assert all(tuple(memory[p]) == state[p] and tuple(counts[p]) == edges[p]
                   for p in sites)
        held = sum(m[0] + m[1] for m in memory.values())
        escaped = sum(counts[p][d] for p in sites for d in range(2)
                      if target(p, d) not in memory)
        assert held + escaped == len(inputs)

    pending = []
    for end in range(1, len(sources) + 1):
        pending.append(sources[end - 1])
        if rng.randrange(3) == 0:
            drain()
            verify(sources[:end], False)
    drain()
    verify(sources, False)
    for p in sites:
        if memory[p][:2] == [1, 1]:
            memory[p][:2] = [0, 0]
            send(p, (0, 1))
            drain()
    verify(sources, True)


def main():
    words = 0
    for size in range(13):
        for word in product(range(2), repeat=size):
            state, edges = [0]*4, [0, 0]
            for d in word:
                for outgoing in receive(state, d):
                    edges[outgoing] += 1
            assert (tuple(state), tuple(edges)) == formula(word.count(0), word.count(1), False)
            words += 1
    sites = [(i, layer-i) for layer in range(5) for i in range(layer + 1)]
    rng = Random(415)
    for trial in range(200):
        sources = [(rng.choice(sites[:6]), rng.randrange(2)) for _ in range(35)]
        events(sites, sources, rng)
    for a, b in ((4, 0), (2, 2)):
        sources = [((0, 0), 0)]*a + [((0, 0), 1)]*b
        state, edges = bulk(sites[:3], sources, True)
        print((a, b), 'retained', {p: sum(m[:2]) for p, m in state.items()},
              'edge counts', edges)
    print(words, 'local words and 200 seeded schedules passed')


if __name__ == '__main__':
    main()
