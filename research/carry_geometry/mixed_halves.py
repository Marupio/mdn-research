"""Follow twelve times two finite directional half entries on three binary axes."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from research.carry_geometry.carries import frontiers
from research.forward_completion.windows import multiply


def next_layer(front, layer, signed_digits):
    """Gather the three parent carries, keeping either signed remainders or 0 and 1."""
    outgoing = {}
    for cell, amount in front.items():
        if signed_digits and amount < 0:
            outgoing[cell] = -((-amount) // 2)
        else:
            outgoing[cell] = amount // 2

    following = {}
    # Both inputs lie in x,y >= -2, z >= 0 and forward steps preserve these bounds.
    for x in range(-2, layer + 3):
        for y in range(-2, layer - x + 1):
            z = layer - x - y
            amount = (outgoing.get((x-1, y, z), 0) + outgoing.get((x, y-1, z), 0)
                      + outgoing.get((x, y, z-1), 0))
            if amount:
                following[x, y, z] = amount
    return following


def run():
    """Check the complete product and the two finite witnesses for continued growth."""
    # X half = 1/X - (Y+Z)/X². The second entry exchanges X and Y.
    x_half = {(-1, 0, 0): 1, (-2, 1, 0): -1, (-2, 0, 1): -1}
    y_half = {(0, -1, 0): 1, (1, -2, 0): -1, (0, -2, 1): -1}
    pair = multiply(x_half, y_half)
    pair_front = next_layer(pair, -1, True)
    assert pair_front == {(0, -1, 0): 1, (-1, 0, 0): 1, (-1, -1, 1): 1}
    assert not next_layer(pair_front, 0, True)
    print("Half entries alone, signed digits: one positive pair fires, then the front empties.")
    product = multiply({(0, 0, 0): 12}, pair)
    assert product == {(-1, -1, 0): 24, (-2, -2, 2): 12,
                       (0, -2, 0): -12, (-2, 0, 0): -12}
    print("Input on layer -2:", sorted(product.items()))
    signed = standard = product
    bare = iter(frontiers(12, 2, 3, 30))
    print("layer | diagonal of bare 12 | diagonal with signed digits | diagonal with 0,1 digits")
    for layer in range(-2, 31):
        if layer >= 0:
            bare_front = next(bare)
            if layer in (3, 6, 9, 12, 30):
                centre = (layer//3,)*3
                print(layer, bare_front.get(centre, 0), signed.get(centre, 0),
                      standard.get(centre, 0), sep=" | ")
        if layer == 6:
            assert min(signed.values()) > 0
            assert sum(standard.values()) == -36
            print("At layer 6 all signed-policy arrivals are nonnegative. "
                  "The standard-policy arrivals have signed sum -36.")
        if layer == 9:
            assert min(signed.values()) > 0 and signed[3, 3, 3] == 23
            print("At layer 9 the signed-policy front dominates twelve at (3,3,3).")
        signed = next_layer(signed, layer + 1, True)
        standard = next_layer(standard, layer + 1, False)


if __name__ == "__main__":
    run()
