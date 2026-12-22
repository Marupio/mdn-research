"""Parity-triggered carries. Full integer residuals stay separate from displayed digits."""
from itertools import product
from pathlib import Path
import subprocess
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"research"/"forward_completion"))
from windows import add, sites, sweep


def parity(a):
    """Even layers with an odd count. Works on signed, unsettled entries too."""
    layers = set()
    for (i,j),n in a.items():
        if n%2 and (i+j)%2==0:
            layers.symmetric_difference_update({i+j})
    return layers


def interact(a,b):
    """Combine complete inputs before performing the ordinary window sweep."""
    bonus = {(d//2,d//2):2 for d in parity(a) & parity(b)}
    return add(add(a,b),bonus)


def coordinates(pile):
    """A second exact equality test. Reverse carries eliminate Y, with X formal."""
    from math import comb
    v = {}
    for (i,j),weight in pile.items():
        for k in range(j+1):
            v[i+k] = v.get(i+k,0)+weight*comb(j,k)*(-1)**k*2**(j-k)
    return {i:n for i,n in v.items() if n}


def check_windows():
    points = [p for d in range(4) for p in sites(2,d)]
    grids = [dict(zip(points,bits)) for bits in product((0,1),repeat=len(points))]
    cancel = 0
    for a in grids:
        digits,rest = sweep(interact(a,a),2,2,4)
        assert coordinates(add(digits,rest))==coordinates(interact(a,a))
        cancel += not digits
        inverse = add({},a,-1)
        for d in parity(a):
            inverse = add(inverse,{(d//2,d//2):-2})
        assert not interact(a,inverse)
    assert cancel==64
    # All 64 whole inputs through layer 2. Observe through layer 3 so the first
    # two triggers both have room to emit. Compare full signed piles too.
    inputs = [{p:bit for p,bit in zip(points,bits)} for bits in product((0,1),repeat=6)]
    for a,b,c in product(inputs,repeat=3):
        left = interact(interact(a,b),c)
        right = interact(a,interact(b,c))
        assert left==right
    print(len(inputs)**3,"exact triples,",cancel,"self-cancellations among",len(grids),"windows")


def check_examples(native):
    a,b = {(2,0):1},{(0,2):1}
    outcome = interact(a,b)
    expected = {(2,0):1,(0,2):1,(2,1):1,(1,2):1}
    assert sweep(outcome,2,2,4)==(expected,{})
    assert sweep(outcome,2,2,3)==(add(a,b),{(2,1):1,(1,2):1})
    # An alternative display of a uses a signed reverse carry.
    alternate = {(1,0):2,(1,1):-1}
    assert coordinates(interact(alternate,b))==coordinates(outcome)
    assert not interact({(1,1):-1},{(1,1):-1})
    if native:
        reply = subprocess.check_output([native],text=True,input="2 0 1\n0 2 1\n1 1 2\n")
        assert {(int(i),int(j)):int(n) for i,j,n in map(str.split,reply.splitlines())}==expected
    # A linear bit reading survives each ordinary carry iff every adjacent pair
    # of weights agrees. Check all masks of a seven-cell layer.
    good = [w for w in product((0,1),repeat=7)
            if all((a+b)%2==0 for a,b in zip(w,w[1:]))]
    assert good==[(0,)*7,(1,)*7]
    print("Hand examples, residuals and masks passed. Native:",bool(native))


if __name__=="__main__":
    check_examples(sys.argv[1] if len(sys.argv)>1 else None)
    check_windows()
