"""Integer certificates and further checks on precision, reciprocity and shortest cases."""
from itertools import product
from chain import (X, Y, add, classify, generator, multiply, obstruction, polynomial,
                   sweep, delayed, profile)
from local import feasible


def power(a, n):
    """Finite convolution power."""
    g = {(0, 0): 1}
    for _ in range(n):
        g = multiply(g, a)
    return g


def times(*args):
    """Product of a list of grids."""
    g = {(0, 0): 1}
    for factor in args:
        g = multiply(g, factor)
    return g


def check_inverse():
    """Clear all denominators in the claimed infinite digit identity."""
    one = {(0, 0): 1}
    a = add(one, power(X, 2), -1)
    b = add(one, power(X, 6), -1)
    c = add(one, Y, -1)
    common = times(a, b, c)
    numerator = add(common, times(X, b, c))
    numerator = add(numerator, times(Y, power(X, 3), common))
    numerator = add(numerator, times(Y, {(6, 0): 1, (7, 0): 1, (8, 0): 1}, a, c))
    numerator = add(numerator, times(power(X, 3), power(Y, 2), a, b))
    unit = {(0, 0): 1, (1, 0): -1, (2, 0): 1}
    delta = add(times(numerator, unit), common, -1)
    assert polynomial(delta) == {} and sweep(delta, 2, 2, 20) == ({}, {})
    print("Cleared digit identity verified by exact polynomial and carry sweep")


def check_limits():
    """Test the deadline and count all finite words through length ten."""
    count = 0
    for m in range(9):
        bound = m+1+(m-1)**2//4
        r = 2+m//2
        word = "+"*(m+1) if m < 3 else delayed(r)
        assert obstruction(word, 2**m, bound)[0] == bound-1
        assert feasible(word, 2**m, bound)
        assert not feasible(word, 2**m, bound+1)
        failures = {}
        for n in range(1, 11):
            for w in map("".join, product("+-", repeat=n-1)):
                key = tuple(sorted(generator(w).items()))
                if key not in failures:
                    failures[key] = obstruction(w, 2**m, bound)[0]
                j = failures[key]
                assert (j is None) == (classify(w, 2**m)[0] != "impossible")
                count += 1
        print("v2 =", m, "latest layer", bound, "attained with", len(word)+1, "links")
    print(count, "word/gap comparisons (equal generators reused)")
    for m in range(3, 13):
        assert feasible("+++", 2**m, 2*m-1)
        assert not feasible("+++", 2**m, 2*m)
    assert classify("+-+-+", 2)[0] == "infinite"
    assert all(classify(w, 2)[0] != "infinite" for k in range(5)
               for w in map("".join, product("+-", repeat=k)))
    print("Four-link deadlines verified for m = 3 through 12 and six-link exception checked")


def check_flux():
    """Compare the reciprocal monomials and two simple X,Y conductance orders."""
    tested = 0
    for n in range(2, 9):
        for w in map("".join, product("+-", repeat=n-1)):
            if classify(w, n)[0] == "impossible":
                continue
            q, sites, _ = profile(w, n, 10)
            rises = [w[:j].count("+")-w[:j].count("-") for j in range(n)]
            for j, v in enumerate(rises):
                conductance = {(max(rises)-v, v-min(rises)): 1}
                flux = multiply(conductance, add(sites[j+1], sites[j], -1))
                expected = multiply(q, {(max(rises)-min(rises),)*2: 1})
                err = add(flux, expected, -1)
                digits, tail = sweep(err, 2, 2, 10)
                assert not digits and polynomial(tail) == polynomial(err)
                tested += 1
    print(tested, "reciprocal monomial flux comparisons")
    for order in ("XYYY", "YYXY"):
        # Q=2/(1+X), finite partial geometric sum with its exact error
        q = {(j, 0): 2*(-1)**j for j in range(10)}
        total = {}
        for link in order:
            step = multiply(q, Y if link == "X" else X)
            flux = multiply(step, X if link == "X" else Y)
            assert flux == multiply(q, {(1, 1): 1})
            total = add(total, step)
        assert polynomial(add(total, {(0, 0): 4}, -1)) == {10: -4}
    print("XYYY and YYXY share the exact endpoint error -4X^10")


if __name__ == "__main__":
    check_inverse()
    check_limits()
    check_flux()
