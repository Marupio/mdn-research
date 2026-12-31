"""Check the new walk on real finite two-coordinate grids.

Usage: python3 -B grids.py /path/to/mdn-research 6
Requires the project motion.panel and motion.compose implementations.
All visible cells enter keys. Unswept tails enter exact polynomial checks.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from math import comb
from pathlib import Path
import sys

from walk import presses


@lru_cache(None)
def monomial(x, y):
    """Exactly eliminate the Y shift using Y=2-X. X is a formal indeterminate."""
    return tuple((x+r, comb(y, r)*(-1)**r * (1 << (y-r))) for r in range(y+1))


def chart(g, length):
    """Return all coefficients of a finite signed grid in the X chart."""
    out = [0]*length
    for (x, y), d in g.items():
        for k, c in monomial(x, y):
            out[k] += d*c
    return out


def product(a, b):
    """Return the full product, without reducing high coefficients."""
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def plus(a, b, sign=1):
    """Add coefficient vectors of matching sizes, optionally negating b."""
    assert len(a) == len(b)
    return [x+sign*y for x, y in zip(a, b)]


def check_step(prev, button, visible, tails, n):
    """Compare exact products to each output including every signed overflow term."""
    a, b = prev
    c, d = button
    full = [plus(product(a, c), product(b, d), -1),
            plus(product(a, d), product(b, c))]
    # At depth 1 all cells are at the origin. Carries to degree 1 can survive.
    size = max(n+1, 2*n-1)
    for exact, out, tail in zip(full, visible, tails):
        assert all(sum(pos) >= n for pos in tail)
        assert all(sum(pos) < n and v == 1 for pos,v in out.items())
        assert exact+[0]*(size-len(exact)) == plus(chart(out,size), chart(tail,size))


def check_live(pair, n):
    """Test both project continuation conditions in the chart."""
    a,b = pair
    assert all((x+y-int(k==0))%2 == 0 for k,(x,y) in enumerate(zip(a,b)))
    residual = plus(product(a,a),product(b,b))
    residual[0] -= 1
    assert all(c % (1 << (n+1-k)) == 0 for k,c in enumerate(residual[:n+1]))


def key(pair, n):
    """Pack both full triangular windows injectively. No address counts are used."""
    out = 0
    width = n*(n+1)//2
    for p, g in enumerate(pair):
        for x, y in g:
            s = x+y
            if s < n:
                out |= 1 << (p*width + s*(s+1)//2 + y)
    return out


def expected(n):
    """Extendible dots by compass and the free even B layers."""
    return 2 if n == 1 else 4 << sum(range(2, n))


def run(motion, n):
    """Test the initial block of actual grid products at one depth."""
    panel = list(motion.panel(n))
    digits = [[chart(g, n) for g in p] for p in panel]
    pair = motion.HOME
    seen = set()
    states = [chart(g, n) for g in pair]
    check_live(states,n)
    moves = list(presses(n))
    size = expected(n)
    assert len(moves) == size-1
    children = defaultdict(lambda: [Counter(), Counter()])
    spill = 0
    sample = []
    for step in range(size):
        if step:
            b = moves[step-1]
            pair, tails = motion.compose(pair,panel[b],n)
            check_step(states,digits[b],pair,tails,n)
            spill += sum(len(g) for g in tails)
            states = [chart(g,n) for g in pair]
            check_live(states,n)
        if n == 6 and 3072 <= step < 3088:
            sample.append(key(pair,3))
        k = key(pair,n)
        assert k not in seen
        seen.add(k)
        if n >= 3:
            old = key(pair,n-1)
            # Undo the coordinate swap. The possible minus sign adds the same
            # carry correction for any two lifts of this particular old point.
            near_zero = pair[1] if (0,0) in pair[0] else pair[0]
            layer = motion.diagonal(near_zero,n-1)
            stripes = (layer[::2].count('1')%2,layer[1::2].count('1')%2)
            children[old][step >= size//2][stripes] += 1
        if n == 4 and step in [63,64]:
            a,b = pair
            print(f'  after {step} presses, A3={motion.diagonal(a,3)}, '
                  f'B2={motion.diagonal(b,2)}, B3={motion.diagonal(b,3)}')
    if n == 6:
        assert sample[2] == sample[8] and len(set(sample)) == 8
        print('  aligned depth-three block, only 8 views after 3072..3087 presses, repeat at 3074 and 3080')
    assert len(seen) == size
    first = [moves.index(i)+1 for i in range(len(panel))]
    assert first == [1,4,8][:len(panel)] + [expected(k)//2 for k in range(4,n+1)]
    if n >= 3:
        assert len(children) == expected(n-1)
        half = size//(2*expected(n-1))
        for before,after in children.values():
            assert sum(before.values()) == sum(after.values()) == half
            if n >= 4:
                assert len(before) == len(after) == 1
                x,y = next(iter(before))
                assert next(iter(after)) == (1-x,1-y)
        assert moves.count(len(panel)-1) == 1
        assert sum(i>0 for i in moves) == size//4-1
    print(f'depth {n}, {size} visible pairs, {len(children)} parent splits, '
          f'first uses {first}, {spill} signed tail entries',flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('run with assertions')
    sys.path.insert(0,str(Path(sys.argv[1]).resolve()/'research/binary_circle'))
    import motion
    for n in range(1,int(sys.argv[2])+1):
        run(motion, n)
