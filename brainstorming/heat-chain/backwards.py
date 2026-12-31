"""One step into the past via finite determinants, contraction and integer chart powers."""

from itertools import product
from chain import X, Y, add, multiply, reciprocal, sweep, polynomial
from echo import EXAMPLES, cold, next_state, read, observe

ONE = {(0, 0): 1}


def step_back(word, gap, n):
    """Compute the measured site of the unique predecessor by a finite continued fraction."""
    numerator, denominator = {}, ONE
    for sign in word:
        left, right = (X, Y) if sign == "+" else (Y, X)
        numerator, denominator = (multiply(right, denominator),
                                  add(denominator, multiply(left, numerator), -1))
    inv, tail = reciprocal(denominator, 2, 2, n)
    target = multiply({(0, 0): gap}, numerator)
    value, rest = sweep(multiply(inv, target), 2, 2, n)
    err = add(multiply(value, denominator), target, -1)
    visible, overflow = sweep(err, 2, 2, n)
    assert not visible and polynomial(overflow) == polynomial(err)
    return value, (tail, rest, overflow)


def fixed_point(word, gap, n):
    """Compute all predecessor windows via b+Wu. Keep entire finite iterates."""
    state = cold(word, gap)
    for _ in range(n):
        nxt = next_state(word, state)
        state = [state[0]]+[add(a, b) for a, b in zip(state[1:-1], nxt[1:-1])]+[state[-1]]
    return state


def clock_limit(word, gap, n, k):
    """Binary chart residues for u(2^k−1) by block doubling, without a long run."""
    # Keep only the residues of this independent measurement. The primary
    # grid calculations above return their whole unswept terms.
    def plus(p, q):
        return tuple((a+b) % (1 << (n-i)) for i, (a, b) in enumerate(zip(p, q)))

    def times(p, q):
        result = [0]*n
        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(q[:n-i]):
                    result[i+j] += a*b
        return tuple(value % (1 << (n-i)) for i, value in enumerate(result))

    def compose(a, b):
        out = []
        for row in a:
            line = []
            for col in zip(*b):
                v = zero
                for x, y in zip(row, col):
                    if any(x) and any(y):
                        v = plus(v, times(x, y))
                line.append(v)
            out.append(line)
        return out

    zero = (0,)*n
    unit, x = (1,)+zero[1:], (0, 1)+zero[2:]
    y = (2, -1)+zero[2:]
    size = len(word)+1
    step = [[zero]*size for _ in range(size)]
    for i, s in enumerate(word):
        left, right = (x, y) if s == "+" else (y, x)
        step[i][i] = (-1,)+zero[1:]
        if i:
            step[i][i-1] = left
        step[i][i+1] = right if i+2 < size else tuple(gap*v for v in right)
    step[-1][-1] = unit
    column = [[zero] for _ in word]+[[unit]]
    for _ in range(k):
        column = compose(step, column)
        step = compose(step, step)
    return [z[0] for z in column[:-1]]


def check():
    """Test all seven-switch predecessors and fixed-window clock convergence."""
    m, n = 3, 17
    table = {}
    for w in map("".join, product("+-", repeat=7)):
        grid, tails = step_back(w, 8, n)
        state = fixed_point(w, 8, n)
        assert observe(state[-2], n)[0] == set(grid)
        assert not any(observe(g, n)[0] for g in next_state(w, state)[1:-1])
        key = read(grid, 7, m)
        assert key not in table
        table[key] = w
        if w in EXAMPLES:
            print(w, "tick -1", key)
    for h in range(1, 8):
        assert len({(v[:h], w[-h:]) for v, w in table.items()}) == 2**h
    print(len(table), "predecessors and triangular prefix correspondences verified")
    for w in EXAMPLES:
        state = fixed_point(w, 8, n)
        expected = []
        for g in state[1:-1]:
            p = polynomial(g)
            expected.append(tuple(p.get(i, 0) % (1 << (n-i)) for i in range(n)))
        for k in (4, 8, 12, 13, 14):
            result = clock_limit(w, 8, n, k)
            assert (result == expected) == (m+1+k >= n)
    print("Three full states at depth 17 checked at ticks 15, 255, 4095, 8191 and 16383")


if __name__ == "__main__":
    check()
