"""Independent cold traces in the univariate integer chart, with no grid sweep."""
from itertools import product
from math import comb
import json
import sys


def measured(word, tick):
    """Observe the last interior site with gap 8 via powers of the neighbour operator."""
    # Adjacency-only walks. Insert the intervening stationary steps by the
    # binomial formula for (A-I)^j, summing j over all earlier injections.
    degree = tick+1
    answer = [0]*degree
    active = [[0]*degree for _ in word]
    active[-1][:2] = [16, -8] if word[-1] == "+" else [0, 8]
    for hops in range(tick):
        weight = sum((-1)**(j-hops)*comb(j, hops) for j in range(hops, tick))
        for i, v in enumerate(active[-1]):
            answer[i] += weight*v
        if hops+1 == tick:
            break
        following = [[0]*degree for _ in word]
        for i, row in enumerate(active):
            for k in (i-1, i+1):
                if 0 <= k < len(word):
                    x = (k > i) == (word[k] == "+")
                    for j, v in enumerate(row[:-1]):
                        if x:
                            following[k][j+1] += v
                        else:
                            following[k][j] += 2*v
                            following[k][j+1] -= v
        active = following
    return answer


def digits(coeff, depth):
    """Strip entire X columns by reading low binary bits of chart coefficient x."""
    p = list(coeff)+[0]*depth
    result = [0]*(depth**2)
    for x in range(depth):
        bits = p[x] % 2**(depth-x)
        for y in range(depth-x):
            if bits >> y & 1:
                result[x+depth*y] = 1
                for j in range(y+1):
                    p[x+j] -= (-1)**j*comb(y, j)*2**(y-j)
        assert p[x] % 2**(depth-x) == 0
    return "".join(map(str, result))


if __name__ == "__main__":
    words = list(map("".join, product("+-", repeat=7)))
    traces = [[digits(measured(w, t), 17) for w in words] for t in range(17)]
    if "--json" in sys.argv:
        print(json.dumps(traces))
    else:
        from echo import observe, snapshot
        for t, row in enumerate(traces):
            for w, predicted in zip(words, row):
                actual, tail = observe(snapshot(w, 8, t), 17)
                assert actual == {(i % 17, i // 17) for i, b in enumerate(predicted) if b == "1"}
        print("2,176 whole windows verified by a separate chart and walk expansion")
