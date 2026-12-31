"""Exact finite checks for the one-phase binary display."""
from itertools import combinations, product

axis = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]
corners = list(product((-1, 1), repeat=2))


def first_layer(origin, x, y):
    """Keep the origin and its children, dropping all destinations above them."""
    a, b = origin
    return (a % 2, b % 2, (x[0]+a//2) % 2, (x[1]+b//2) % 2,
            (y[0]+a//2) % 2, (y[1]+b//2) % 2)


def carry_options(value, alphabet):
    a, b = value
    return {((a-x)//2, (b-y)//2) for x, y in alphabet
            if (a-x) % 2 == (b-y) % 2 == 0}


def transition_test(pair):
    """Check the priority rounding rule on a small box of inputs."""
    first = 0 if pair[0][0] != pair[1][0] else 1
    second = 1-first
    for v in product(range(-8, 9), repeat=2):
        options = carry_options(v, axis+list(pair))
        assert any(abs(c[first]) <= abs(v[first])//2 and
                   (v[first] % 2 or abs(c[second]) <= abs(v[second])//2)
                   for c in options)


if __name__ == '__main__':
    seen = {first_layer(*grid) for grid in product(axis, repeat=3)}
    assert first_layer((1, 1), (0, 0), (0, 0)) not in seen
    assert first_layer((1, 0), (1, 1), (0, 1)) not in seen
    print(f'Binary classes through layer one: {len(seen)}/64')
    for a, b in corners:
        opposite = (-a, -b)
        assert carry_options(opposite, axis+[(a, b)]) == {opposite}
    for pair in combinations(corners, 2):
        transition_test(pair)
    print('Four one-corner traps and six two-corner transition checks passed.')
